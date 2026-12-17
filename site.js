const labels = [...document.querySelectorAll('[data-en]')]
labels.forEach(el => el.dataset.zh = el.textContent)
document.querySelector('#lang').onclick = () => {
  const en = document.documentElement.lang !== 'en'
  document.documentElement.lang = en ? 'en' : 'zh-CN'
  document.title = en ? 'Xiang Li · Embedded Full-Stack Engineer' : '李翔 Leo · 嵌入式全栈工程师'
  labels.forEach(el => el.textContent = en ? el.dataset.en : el.dataset.zh)
}
