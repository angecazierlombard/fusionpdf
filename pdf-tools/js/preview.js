const _PV_WORKER = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
let _pvUrl = null;

async function showPreview(blob, filename) {
  if (_pvUrl) { try { URL.revokeObjectURL(_pvUrl); } catch(e) {} }
  _pvUrl = URL.createObjectURL(blob);

  const old = document.getElementById('_pvSec');
  if (old) old.remove();

  const isPdf = blob.type === 'application/pdf';
  const hasPdfJs = typeof pdfjsLib !== 'undefined';

  const sec = document.createElement('div');
  sec.id = '_pvSec';
  sec.style.cssText = 'margin-top:20px;text-align:center';
  sec.innerHTML =
    '<p style="font-size:.85rem;font-weight:700;color:#475569;margin-bottom:10px;text-align:left" data-t="preview_title">Aperçu</p>' +
    (isPdf && hasPdfJs ? '<canvas id="_pvCv" style="max-width:100%;border-radius:12px;border:1.5px solid #E2E8F0;display:block;margin:0 auto 14px;box-shadow:0 2px 10px rgba(0,0,0,.08)"></canvas>' : '') +
    '<a id="_pvDl" class="action-btn" style="display:inline-block;text-align:center;text-decoration:none;margin-top:12px" data-t="download_btn">Télécharger</a>';

  const succ = document.getElementById('successBox');
  if (succ) succ.after(sec);
  else document.querySelector('.tool-page').appendChild(sec);

  const dlEl = document.getElementById('_pvDl');
  dlEl.href = _pvUrl;
  dlEl.download = filename;

  if (isPdf && hasPdfJs) {
    try {
      if (!pdfjsLib.GlobalWorkerOptions.workerSrc)
        pdfjsLib.GlobalWorkerOptions.workerSrc = _PV_WORKER;
      const bytes = await blob.arrayBuffer();
      const pdoc = await pdfjsLib.getDocument({data: new Uint8Array(bytes)}).promise;
      const pg = await pdoc.getPage(1);
      const scale = Math.min(1.5, 480 / pg.getViewport({scale: 1}).width);
      const vp = pg.getViewport({scale});
      const cv = document.getElementById('_pvCv');
      cv.width = vp.width;
      cv.height = vp.height;
      await pg.render({canvasContext: cv.getContext('2d'), viewport: vp}).promise;
    } catch(e) {}
  }

  if (typeof applyLang === 'function') applyLang();
}
