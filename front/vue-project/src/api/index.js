import axios from 'axios'

const apiBaseURL = import.meta.env.VITE_API_BASE_URL || '/api'

const client = axios.create({
  baseURL: apiBaseURL,
  timeout: 12000,
})

const wait = (ms) => new Promise((resolve) => window.setTimeout(resolve, ms))

const mockAttractions = [
  {
    id: 'sunrise-cliff',
    name: '云海日出崖',
    rating: 4.9,
    intro: '追日出、看云海、拍山脊线，是清晨出发的首选目的地。',
    story: '这里适合把一天拆成慢节奏：先在山脊边等待云海翻涌，再沿着观景栈道下行到山脚茶园。',
    openTime: '05:30 - 18:30',
    ticket: '60 元起',
    transport: '建议自驾或包车，山路末段更适合灵活接驳。',
    bestTime: '清晨与雨后初晴',
    highlight: '云海、日出、山脊栈道',
    image: 'https://picsum.photos/seed/sunrise-cliff/1400/900',
    thumbnail: 'https://picsum.photos/seed/sunrise-cliff/800/540',
    location: '山地景观带',
    address: '云海观景路 18 号',
    detail_url: 'https://picsum.photos/seed/sunrise-cliff/1400/900',
  },
  {
    id: 'old-town-lights',
    name: '古城灯影街',
    rating: 4.8,
    intro: '夜游古城、看灯笼和旧巷口，是氛围感很强的一站。',
    story: '白天逛街道不如晚上来得完整：石板路会被灯光拉出纹理，临河老店铺会留住晚风和烟火气。',
    openTime: '全天开放',
    ticket: '免费',
    transport: '地铁 + 步行最方便，夜间也适合骑行。',
    bestTime: '傍晚到夜间',
    highlight: '灯笼夜景、河岸、老字号',
    image: 'https://picsum.photos/seed/old-town-lights/1400/900',
    thumbnail: 'https://picsum.photos/seed/old-town-lights/800/540',
    location: '老城核心区',
    address: '灯影街 8 号',
    detail_url: 'https://picsum.photos/seed/old-town-lights/1400/900',
  },
  {
    id: 'lake-gallery',
    name: '湖畔美术馆',
    rating: 4.7,
    intro: '建筑、展览、湖景三件事放在一起，适合轻松游。',
    story: '美术馆临湖而建，展厅动线很短，但视线很长。中午看展，下午坐到草坪边，节奏会慢下来。',
    openTime: '09:00 - 18:00',
    ticket: '40 元起',
    transport: '公共交通直达，建议预留半天。',
    bestTime: '上午与午后',
    highlight: '展览、建筑、湖岸草坪',
    image: 'https://picsum.photos/seed/lake-gallery/1400/900',
    thumbnail: 'https://picsum.photos/seed/lake-gallery/800/540',
    location: '湖滨文化带',
    address: '湖畔路 28 号',
    detail_url: 'https://picsum.photos/seed/lake-gallery/1400/900',
  },
  {
    id: 'tea-terrace',
    name: '梯田茶坡',
    rating: 4.9,
    intro: '把茶园和梯田一起看，层次很强，适合慢慢走。',
    story: '茶坡的坡度、梯田的折线和远处村落的屋檐会在同一条视线上叠起来，拍照和徒步都适合。',
    openTime: '06:00 - 19:00',
    ticket: '30 元起',
    transport: '建议包车或拼车，村道较窄。',
    bestTime: '清晨、雨后、日落前',
    highlight: '茶园、梯田、轻徒步',
    image: 'https://picsum.photos/seed/tea-terrace/1400/900',
    thumbnail: 'https://picsum.photos/seed/tea-terrace/800/540',
    location: '郊外山谷',
    address: '茶坡村 1 号',
    detail_url: 'https://picsum.photos/seed/tea-terrace/1400/900',
  },
  {
    id: 'river-food-street',
    name: '河岸美食长街',
    rating: 4.6,
    intro: '吃一条街就够了，主打烟火气和夜宵氛围。',
    story: '从小吃摊到老字号再到深夜酒馆，整条街的节奏像一段不断加速的旅行 BGM。',
    openTime: '11:00 - 02:00',
    ticket: '免费',
    transport: '地铁后步行即可，夜间人多注意时间。',
    bestTime: '晚饭后',
    highlight: '小吃、夜宵、河景',
    image: 'https://picsum.photos/seed/river-food-street/1400/900',
    thumbnail: 'https://picsum.photos/seed/river-food-street/800/540',
    location: '河岸商业带',
    address: '滨河路 66 号',
    detail_url: 'https://picsum.photos/seed/river-food-street/1400/900',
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
    image: 'https://picsum.photos/seed/forest-museum/1400/900',
    thumbnail: 'https://picsum.photos/seed/forest-museum/800/540',
    location: '城市绿地',
    address: '森林路 12 号',
    detail_url: 'https://picsum.photos/seed/forest-museum/1400/900',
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
    image: 'https://picsum.photos/seed/cliff-route/1400/900',
    thumbnail: 'https://picsum.photos/seed/cliff-route/800/540',
    location: '海岸线',
    address: '悬崖公路 88 号',
    detail_url: 'https://picsum.photos/seed/cliff-route/1400/900',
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
    image: 'https://picsum.photos/seed/market-arcade/1400/900',
    thumbnail: 'https://picsum.photos/seed/market-arcade/800/540',
    location: '老城区',
    address: '骑楼街 5 号',
    detail_url: 'https://picsum.photos/seed/market-arcade/1400/900',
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
    image: 'https://picsum.photos/seed/mountain-temple/1400/900',
    thumbnail: 'https://picsum.photos/seed/mountain-temple/800/540',
    location: '山顶平台',
    address: '云顶路 19 号',
    detail_url: 'https://picsum.photos/seed/mountain-temple/1400/900',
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
    image: 'https://picsum.photos/seed/creative-dock/1400/900',
    thumbnail: 'https://picsum.photos/seed/creative-dock/800/540',
    location: '港口更新区',
    address: '码头路 4 号',
    detail_url: 'https://picsum.photos/seed/creative-dock/1400/900',
  },
]

function normalizeAttraction(item) {
  if (!item) {
    return null
  }

  return {
    id: item.id ?? item.poi_id ?? item.poiId ?? item.name,
    name: item.name,
    rating: Number(item.rating ?? item.score ?? item.heat_score ?? 0),
    intro: item.intro ?? item.features ?? item.highlight ?? '',
    story: item.story ?? item.description ?? item.features ?? '',
    openTime: item.openTime ?? item.open_time ?? '全天开放',
    ticket: item.ticket ?? item.price ?? '免费',
    transport: item.transport ?? item.distance ?? '请参考现场交通信息',
    bestTime: item.bestTime ?? item.best_time ?? '白天',
    highlight: item.highlight ?? item.tags ?? '',
    image: item.image ?? item.cover_image ?? item.thumbnail ?? item.coverImage ?? '',
    thumbnail: item.thumbnail ?? item.image ?? item.cover_image ?? '',
    location: item.location ?? item.district ?? item.zone ?? '',
    address: item.address ?? item.detail_url ?? '',
    detail_url: item.detail_url ?? item.detailUrl ?? item.address ?? '',
  }
}

function normalizeAttractionList(items) {
  return (Array.isArray(items) ? items : []).map(normalizeAttraction).filter(Boolean)
}

async function fallbackRequest(path, fallbackPath) {
  try {
    const { data } = await client.get(path)
    return data
  } catch (primaryError) {
    if (!fallbackPath) {
      throw primaryError
    }

    const { data } = await client.get(fallbackPath)
    return data
  }
}

function extractListPayload(data) {
  const list = data?.data ?? data?.items ?? data?.result ?? data
  return normalizeAttractionList(list)
}

function extractDetailPayload(data) {
  const detail = data?.data ?? data?.result ?? data
  return normalizeAttraction(detail)
}

export async function getTopAttractions() {
  try {
    const data = await fallbackRequest('/attraction/recommend', '/attractions/top10')
    const list = extractListPayload(data)
    if (list.length) {
      return list.slice(0, 10)
    }

    throw new Error('Empty list')
  } catch (error) {
    await wait(420)
    return mockAttractions.slice(0, 10)
  }
}

export async function getAttractionDetail(id) {
  try {
    const data = await fallbackRequest(`/attraction/detail/${id}`, `/attractions/${id}`)
    const detail = extractDetailPayload(data)
    if (detail) {
      return detail
    }

    throw new Error('Empty detail')
  } catch (error) {
    await wait(320)
    return mockAttractions.find((item) => item.id === id) ?? null
  }
}

function pickEmoji(title) {
  const t = (title || '').toLowerCase()
  if (/早|晨|日出|朝|morning|breakfast/.test(t)) return '☀️'
  if (/午|noon|lunch/.test(t)) return '☕'
  if (/晚|夜|night|dinner|灯|bar/.test(t)) return '🌙'
  if (/吃|食|餐|food|restaurant|小吃|馆|面|饭|锅/.test(t)) return '🍜'
  if (/庙|寺|museum|博物|展|gallery|馆/.test(t)) return '🏛️'
  if (/山|峰|cliff|hike|徒步|登|步道/.test(t)) return '🥾'
  if (/湖|海|water|river|河|船|boat/.test(t)) return '🌊'
  if (/茶|tea|coffee|咖啡/.test(t)) return '🍵'
  if (/购|market|market|市集|街|shop|买/.test(t)) return '🛍️'
  return '📍'
}

export async function generateTravelPlan(payload) {
  try {
    const submitPayload = {
      destination: payload.destination,
      days: payload.days,
      preferences: Array.isArray(payload.preferences)
        ? payload.preferences.join('、')
        : (payload.preferences || undefined),
    }

    const { data: submitData } = await client.post('/travel/generate', submitPayload)
    const taskId = submitData?.task_id

    if (!taskId) {
      throw new Error('No task_id returned from backend')
    }

    let planData = null
    for (let i = 0; i < 60; i++) {
      await wait(3000)
      const { data: taskData } = await client.get(`/travel/tasks/${taskId}`)

      if (taskData.status === 'SUCCESS') {
        planData = taskData.result
        break
      } else if (taskData.status === 'FAILURE') {
        throw new Error(taskData.error || 'Task generation failed')
      }
    }

    if (!planData) {
      throw new Error('Task polling timeout')
    }

    const itinerary = planData.itinerary || []
    const days = planData.days || itinerary.length || 1
    const destination = planData.destination || payload.destination || '未命名目的地'
    const preferencesStr = planData.preferences || ''
    const preferences = preferencesStr
      ? preferencesStr.split(/[,，、]/).map((s) => s.trim()).filter(Boolean)
      : []

    return {
      destination,
      days,
      preferences,
      welcome: planData.notes || '已生成行程。',
      tone: preferencesStr || '平衡型',
      weather_summary: planData.weather_summary || [],
      hotel_recommendations: planData.hotel_recommendations || [],
      attraction_image_urls: planData.attraction_image_urls || [],
      daysPlan: itinerary.map((day) => ({
        day: day.day,
        title: `${destination} · Day ${day.day}`,
        date: `D${day.day}`,
        summary: (day.items || []).map((it) => it.title).join(' → ') || '',
        items: (day.items || []).map((it) => ({
          time: it.time,
          emoji: pickEmoji(it.title),
          activity: it.title,
          location: it.location || '',
        })),
      })),
    }
  } catch (error) {
    console.warn('[generateTravelPlan] 后端调用失败，降级为 mock 数据:', error?.message || error)

    await wait(900)

    const days = Math.max(1, Math.min(14, Number(payload?.days) || 1))
    const prefRaw = payload?.preferences || ''
    const preferences = Array.isArray(prefRaw)
      ? prefRaw
      : prefRaw.split(/[,，、]/).map((s) => s.trim()).filter(Boolean)
    const destination = payload?.destination || '未命名目的地'
    const focusText = preferences.length ? preferences.join(' · ') : '轻松节奏'

    const reason = error?.message || '未知错误'

    const today = new Date()
    const mockWeather = Array.from({ length: days }, (_, i) => {
      const d = new Date(today)
      d.setDate(d.getDate() + i)
      const ds = d.toISOString().slice(0, 10)
      return {
        date: ds,
        dayweather: '晴',
        nightweather: '多云',
        daytemp: String(22 + Math.floor(Math.random() * 10)),
        nighttemp: String(12 + Math.floor(Math.random() * 8)),
        suggestion: '天气适宜出行，建议做好防晒。',
      }
    })

    const mockHotels = [
      { name: '城市中心度假酒店', price: '380 元起', image: 'https://loremflickr.com/400/300/hotel,resort?lock=1', rating: 4.7, address: '市中心人民路 66 号' },
      { name: '湖畔轻奢民宿', price: '260 元起', image: 'https://loremflickr.com/400/300/boutique,room?lock=2', rating: 4.5, address: '湖滨南路 128 号' },
      { name: '设计师青年旅舍', price: '120 元起', image: 'https://loremflickr.com/400/300/hostel,design?lock=3', rating: 4.3, address: '创意园区 8 号楼' },
      { name: '禅意山居客栈', price: '450 元起', image: 'https://loremflickr.com/400/300/mountain,inn?lock=4', rating: 4.8, address: '山前路 19 号' },
    ]

    const mockImages = [
      'https://picsum.photos/seed/spot1/800/600',
      'https://picsum.photos/seed/spot2/800/600',
      'https://picsum.photos/seed/spot3/800/600',
      'https://picsum.photos/seed/spot4/800/600',
      'https://picsum.photos/seed/spot5/800/600',
      'https://picsum.photos/seed/spot6/800/600',
    ]

    return {
      destination,
      days,
      preferences,
      welcome: `[降级] 后端未就绪（${reason}），以下为模拟行程。`,
      tone: focusText,
      weather_summary: mockWeather,
      hotel_recommendations: mockHotels,
      attraction_image_urls: mockImages,
      daysPlan: Array.from({ length: days }, (_, index) => {
        const attraction = mockAttractions[index % mockAttractions.length]
        return {
          day: index + 1,
          title: `${destination} · Day ${index + 1}`,
          date: `D${index + 1}`,
          summary: `${focusText}，推荐围绕 ${attraction.name} 组织当日行程。`,
          attraction,
          items: [
            { time: '08:30', emoji: '☀️', activity: '早餐后出发，先做城市热身', location: destination },
            { time: '11:00', emoji: '📍', activity: `${attraction.name} 深度游览`, location: attraction.name },
            { time: '14:30', emoji: '☕', activity: `${attraction.highlight} 与周边休息`, location: attraction.address },
            { time: '18:30', emoji: '🍜', activity: '晚餐与夜景串联收尾', location: destination },
          ],
        }
      }),
    }
  }
}

export { mockAttractions }
