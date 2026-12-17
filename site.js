const labels = [...document.querySelectorAll('[data-en]')]
labels.forEach(el => el.dataset.zh = el.textContent)
document.querySelector('#lang').onclick = () => {
  const en = document.documentElement.lang !== 'en'
  document.documentElement.lang = en ? 'en' : 'zh-CN'
  document.title = en ? 'Xiang Li · Embedded Full-Stack Engineer' : '李翔 Leo · 嵌入式全栈工程师'
  labels.forEach(el => el.textContent = en ? el.dataset.en : el.dataset.zh)
}

const filters = [...document.querySelectorAll('.filters button')]
const stories = [...document.querySelectorAll('#projects article')]
function selectGroup(group) {
  filters.forEach((button, index) => button.setAttribute('aria-pressed', String(group === index)))
  stories.forEach(article => article.hidden = group !== 0 && Number(article.dataset.group) !== group)
}
filters.forEach((button, index) => button.addEventListener('click', () => selectGroup(index)))
window.addEventListener('hashchange', () => {
  const story = stories.find(item => item.id && '#' + item.id === location.hash)
  if (story && story.hidden) {
    selectGroup(0)
    story.scrollIntoView()
  }
})
