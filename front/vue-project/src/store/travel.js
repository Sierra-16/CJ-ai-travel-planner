import { reactive } from 'vue'

const thumbnail = (seed) => `https://picsum.photos/seed/${seed}/480/320`
const banner = (seed) => `https://picsum.photos/seed/${seed}/1600/900`

const attractions = [
  {
    id: 'sunrise-cliff',
    name: '云海日出崖',
    rating: 4.9,
    intro: '追日出、看云海、拍山脊线，是清晨出发的首选目的地。',
    story: '这里适合把一天拆成慢节奏：先在山脊边等待云海翻涌，再沿着观景栈道下行到山脚茶园。傍晚还能在高处看见层层金色光线落到山谷里。',
    openTime: '05:30 - 18:30',
    ticket: '60 元起',
    transport: '建议自驾或包车，山路末段更适合灵活接驳。',
    bestTime: '清晨与雨后初晴',
    highlight: '云海、日出、山脊栈道',
    image: banner('sunrise-cliff'),
    thumbnail: thumbnail('sunrise-cliff'),
  },
  {
    id: 'old-town-lights',
    name: '古城灯影街',
    rating: 4.8,
    intro: '夜游古城、看灯笼和旧巷口，是氛围感很强的一站。',
    story: '白天逛街道不如晚上来得完整：石板路会被灯光拉出纹理，临河的老店铺会把晚风和烟火气一起留给你。',
    openTime: '全天开放',
    ticket: '免费',
    transport: '地铁 + 步行最方便，夜间也适合骑行。',
    bestTime: '傍晚到夜间',
    highlight: '灯笼夜景、河岸、老字号',
    image: banner('old-town-lights'),
    thumbnail: thumbnail('old-town-lights'),
  },
  {
    id: 'lake-gallery',
    name: '湖畔美术馆',
    rating: 4.7,
    intro: '建筑、展览、湖景三件事放在一起，适合轻松游。',
    story: '美术馆临湖而建，展厅动线很短，但视线很长。中午看展，下午坐到草坪边，湖面和建筑轮廓会把节奏放慢。',
    openTime: '09:00 - 18:00',
    ticket: '40 元起',
    transport: '公共交通直达，建议预留半天。',
    bestTime: '上午与午后',
    highlight: '展览、建筑、湖岸草坪',
    image: banner('lake-gallery'),
    thumbnail: thumbnail('lake-gallery'),
  },
  {
    id: 'tea-terrace',
    name: '梯田茶坡',
    rating: 4.9,
    intro: '把茶园和梯田一起看，层次很强，适合慢慢走。',
    story: '这里的线条感非常强，茶坡的坡度、梯田的折线和远处村落的屋檐会在同一条视线上叠起来。拍照和徒步都很适合。',
    openTime: '06:00 - 19:00',
    ticket: '30 元起',
    transport: '建议包车或拼车，村道较窄。',
    bestTime: '清晨、雨后、日落前',
    highlight: '茶园、梯田、轻徒步',
    image: banner('tea-terrace'),
    thumbnail: thumbnail('tea-terrace'),
  },
  {
    id: 'river-food-street',
    name: '河岸美食长街',
    rating: 4.6,
    intro: '吃一条街就够了，主打烟火气和夜宵氛围。',
    story: '从小吃摊到老字号再到深夜酒馆，整条街的节奏像一段不断加速的旅行BGM。适合安排在旅程的最后一晚。',
    openTime: '11:00 - 02:00',
    ticket: '免费',
    transport: '地铁后步行即可，夜间人多注意时间。',
    bestTime: '晚饭后',
    highlight: '小吃、夜宵、河景',
    image: banner('river-food-street'),
    thumbnail: thumbnail('river-food-street'),
  },
  {
    id: 'forest-museum',
    name: '森林科普馆',
    rating: 4.5,
    intro: '适合带家人或想把旅行放慢的人，信息量很足。',
    story: '科普馆把森林生态拆成很多容易理解的小单元，展厅和户外步道互相衔接，节奏很舒服。',
    openTime: '09:00 - 17:30',
    ticket: '50 元起',
    transport: '公交可达，停车位充足。',
    bestTime: '白天',
    highlight: '科普、亲子、步道',
    image: banner('forest-museum'),
    thumbnail: thumbnail('forest-museum'),
  },
  {
    id: 'cliff-route',
    name: '海岸悬崖线',
    rating: 4.8,
    intro: '景观非常完整，适合喜欢强节奏、强画面的旅人。',
    story: '沿着海岸线一路走，几乎每一处转角都有新的视野。风声、浪声和灯塔一起构成这条路线的主旋律。',
    openTime: '全天开放',
    ticket: '免费',
    transport: '建议自驾，部分路段适合停靠拍照。',
    bestTime: '黄昏与晴天',
    highlight: '悬崖海景、灯塔、步道',
    image: banner('cliff-route'),
    thumbnail: thumbnail('cliff-route'),
  },
  {
    id: 'market-arcade',
    name: '老城骑楼市集',
    rating: 4.4,
    intro: '把城市生活气和旅行感放到一起，适合半日游。',
    story: '骑楼街区的尺度很适合慢慢逛，既能看老建筑，也能顺手买些城市限定的小店伴手礼。',
    openTime: '10:00 - 21:30',
    ticket: '免费',
    transport: '公交和步行最方便。',
    bestTime: '下午到夜间',
    highlight: '骑楼建筑、市集、老字号',
    image: banner('market-arcade'),
    thumbnail: thumbnail('market-arcade'),
  },
  {
    id: 'mountain-temple',
    name: '云顶寺院群',
    rating: 4.7,
    intro: '清静、开阔、适合想要一点停顿感的旅行。',
    story: '寺院群分布在高处台地，视野通透，适合在行程中段安排一段安静的空白时间。',
    openTime: '08:00 - 17:00',
    ticket: '20 元起',
    transport: '建议打车上山，步行下山更轻松。',
    bestTime: '上午',
    highlight: '寺院、台地、远眺',
    image: banner('mountain-temple'),
    thumbnail: thumbnail('mountain-temple'),
  },
  {
    id: 'creative-dock',
    name: '创意码头区',
    rating: 4.6,
    intro: '改造工业风和文创集合在一起，适合喜欢新空间的人。',
    story: '旧码头被改造成展厅、咖啡馆和独立书店，白天和夜晚会是两种截然不同的气质。',
    openTime: '10:00 - 22:00',
    ticket: '免费 / 部分展馆收费',
    transport: '公共交通便利，适合与城市散步路线组合。',
    bestTime: '下午到夜晚',
    highlight: '工业风、咖啡、展览',
    image: banner('creative-dock'),
    thumbnail: thumbnail('creative-dock'),
  },
]

export const travelStore = reactive({
  attractions,
})

export function createMockPlan({ destination, startDate, days, preferences }) {
  const dayCount = Math.max(1, Number(days) || 1)
  const baseDate = startDate ? new Date(startDate) : new Date()
  const preferenceList = Array.isArray(preferences) ? preferences : []
  const preferenceLabels = preferenceList.length ? preferenceList.join('、') : '无特殊偏好'

  const toneMap = {
    '硬核特种兵': '高密度',
    '纯力量/无有氧': '节奏强、步行少',
    '深度文化': '文化优先',
    '美食探索': '餐饮优先',
  }

  const selectedTone = preferenceList.map((item) => toneMap[item]).filter(Boolean).join(' / ') || '平衡型'

  const slots = [
    { time: '08:30', emoji: '🌤️', activity: '早餐后出发，先做城市热身' },
    { time: '11:00', emoji: '📍', activity: '安排核心景点或主题路线' },
    { time: '14:30', emoji: '☕', activity: '午后留给咖啡、展馆或休息' },
    { time: '18:30', emoji: '🍜', activity: '晚餐与夜景串联收尾' },
  ]

  const candidateAttractions = [...travelStore.attractions]
    .sort((a, b) => b.rating - a.rating)
    .slice(0, dayCount + 1)

  const daysPlan = Array.from({ length: dayCount }, (_, index) => {
    const target = candidateAttractions[index % candidateAttractions.length]
    const date = new Date(baseDate)
    date.setDate(baseDate.getDate() + index)
    const formattedDate = date.toLocaleDateString('zh-CN', { month: '2-digit', day: '2-digit', weekday: 'short' })

    return {
      day: index + 1,
      date: formattedDate,
      title: `${destination || '目的地'} · Day ${index + 1}`,
      summary: `${selectedTone} 行程，适合 ${preferenceLabels}。`,
      attraction: target,
      items: slots.map((slot, slotIndex) => ({
        ...slot,
        activity: slotIndex === 1
          ? `${target.name} 深度游览`
          : slotIndex === 2
            ? `${target.highlight} 及周边放松`
            : slotIndex === 3
              ? `${destination || '当地'} 夜游与美食`
              : slot.activity,
      })),
    }
  })

  return {
    destination: destination || '未指定目的地',
    startDate: startDate || '',
    days: dayCount,
    preferences: preferenceList,
    tone: selectedTone,
    welcome: '你好，我会根据你的偏好生成一个更紧凑、更容易执行的旅行计划。',
    daysPlan,
  }
}
