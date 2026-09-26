import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import Login from './pages/login.vue';

const app = createApp(App)

app.component("Login", Login)
app.use(createPinia())
app.use(router)

app.mount('#app')

export default app;