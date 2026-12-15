<template>
  <div class="portfolio-app" :class="{ 'light-mode': !isDarkMode }">
    <div class="noise-overlay"></div>

    <Transition name="fade">
      <div
        v-if="lightbox"
        class="lightbox"
        role="dialog"
        aria-modal="true"
        @click.self="closeLightbox"
      >
        <button class="lightbox-close" @click="closeLightbox" aria-label="Close">
          ✕
        </button>
        <button
          v-if="lightbox.images.length > 1"
          class="lightbox-nav prev"
          @click="stepLightbox(-1)"
          aria-label="Previous image"
        >
          ‹
        </button>
        <figure class="lightbox-figure">
          <img
            :src="lightbox.images[lightbox.index].src"
            :alt="lightbox.images[lightbox.index].caption"
          />
          <figcaption>
            {{ lightbox.images[lightbox.index].caption }}
            <span>{{ lightbox.index + 1 }} / {{ lightbox.images.length }}</span>
          </figcaption>
        </figure>
        <button
          v-if="lightbox.images.length > 1"
          class="lightbox-nav next"
          @click="stepLightbox(1)"
          aria-label="Next image"
        >
          ›
        </button>
      </div>
    </Transition>

    <nav class="nav-container">
      <div class="nav-tabs">
        <button
          v-for="(tab, index) in tabs"
          :key="tab.id"
          class="nav-tab"
          :class="{ active: activeTab === index }"
          @click="activeTab = index"
          :title="tab.name"
          :aria-label="tab.name"
          :aria-current="activeTab === index ? 'page' : undefined"
        >
          <span v-html="tab.icon"></span>
        </button>
        <div class="nav-divider"></div>
        <button
          class="nav-tab theme-toggle"
          @click="toggleTheme"
          :title="isDarkMode ? 'Switch to Light Mode' : 'Switch to Dark Mode'"
          :aria-label="isDarkMode ? 'Switch to Light Mode' : 'Switch to Dark Mode'"
        >
          <span v-if="isDarkMode">
            <svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <circle cx="12" cy="12" r="5" />
              <line x1="12" y1="1" x2="12" y2="3" />
              <line x1="12" y1="21" x2="12" y2="23" />
              <line x1="4.22" y1="4.22" x2="5.64" y2="5.64" />
              <line x1="18.36" y1="18.36" x2="19.78" y2="19.78" />
              <line x1="1" y1="12" x2="3" y2="12" />
              <line x1="21" y1="12" x2="23" y2="12" />
              <line x1="4.22" y1="19.78" x2="5.64" y2="18.36" />
              <line x1="18.36" y1="5.64" x2="19.78" y2="4.22" />
            </svg>
          </span>
          <span v-else>
            <svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
            </svg>
          </span>
        </button>
      </div>
    </nav>

    <div class="app-container" :class="{ 'reverse-layout': activeTab !== 0 }">
      <!-- Profile Card -->
      <aside class="profile-card">
        <div class="profile-inner">
          <div class="profile-image">
            <img
              v-if="isDarkMode"
              src="/profile-bw.jpg"
              alt="Onyinye Achomadu - Full Stack Developer"
            />
            <img
              v-else
              src="/profile.jpg"
              alt="Onyinye Achomadu - Full Stack Developer"
            />
          </div>
          <h1 class="profile-name">Onyinye Achomadu J.</h1>
          <div class="profile-badge"></div>
          <p class="profile-bio">
            Fullstack &amp; Blockchain Developer with 5+ years building
            end-to-end web apps, predictive engines, and decentralized products.
            Frontends in Next.js, TypeScript, and React; backends in Node.js and
            Python; smart contracts in Solidity (EVM, Celo, Soroban) with
            Viem/Wagmi. Miva Computer Science student; Web3Bridge cohort.
          </p>
          <div class="social-links">
            <a
              v-for="social in socials"
              :key="social.name"
              :href="social.link"
              target="_blank"
              rel="noopener noreferrer"
              class="social-link"
              :title="social.name"
              :aria-label="social.name"
            >
              <span v-html="social.icon"></span>
            </a>
          </div>
        </div>
      </aside>

      <!-- Content Area -->
      <main class="content-area">
        <div class="sections-wrapper">
          <Transition name="slide" mode="out-in">
            <!-- Home Section -->
            <section v-if="activeTab === 0" key="home" class="section">
              <div class="section-title">
                <div class="main">FULL-STACK</div>
                <div class="sub">DEVELOPER</div>
              </div>
              <p class="hero-description">
                Fullstack and blockchain developer: responsive frontends (Next.js,
                TypeScript, React), APIs and data (Node.js, Python), and secure
                contracts (Solidity, Celo, Viem/Wagmi). Roles and duties live on
                Experience; selected builds on Projects.
              </p>
              <div class="stats-row">
                <div v-for="stat in stats" :key="stat.label" class="stat-item">
                  <div class="stat-number">{{ stat.value }}</div>
                  <div class="stat-label">{{ stat.label }}</div>
                </div>
              </div>
              <div class="skill-cards">
                <div
                  v-for="skill in skills"
                  :key="skill.title"
                  class="skill-card"
                  :class="skill.color"
                >
                  <span v-html="skill.icon" class="skill-icon"></span>
                  <h3>{{ skill.title }}</h3>
                  <!-- <div class="arrow">→</div> -->
                </div>
              </div>
            </section>

            <!-- Projects Section -->
            <section v-else-if="activeTab === 2" key="projects" class="section">
              <div class="section-title">
                <div class="main">SELECTED</div>
                <div class="sub">PROJECTS</div>
              </div>

              <!-- Featured: BritHarvest -->
              <div id="project-britharvest">
              <article class="featured-project">
                <div class="featured-badges">
                  <span class="badge badge-flagship">★ Flagship project</span>
                  <span class="badge">Live on Celo</span>
                  <span class="badge">🔒 Private repo</span>
                </div>
                <h3 class="featured-name">{{ featuredProject.name }}</h3>
                <p class="featured-tagline">{{ featuredProject.tagline }}</p>
                <a
                  v-if="featuredProject.liveLink"
                  class="featured-live-link"
                  :href="featuredProject.liveLink"
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  britharvest.store ↗
                </a>

                <div class="featured-read-more">
                <div class="featured-gallery">
                  <button
                    v-for="(img, i) in featuredProject.images"
                    :key="img.src"
                    class="gallery-shot"
                    :class="{ main: i === 0 }"
                    @click="openLightbox(featuredProject.images, i)"
                    :aria-label="`Enlarge screenshot: ${img.caption}`"
                  >
                    <img :src="img.src" alt="" loading="lazy" />
                    <span class="gallery-caption">{{ img.caption }}</span>
                  </button>
                </div>

                <p class="featured-description">
                  {{ featuredProject.description }}
                </p>

                <div
                  v-if="featuredProject.resumeDuties?.length"
                  class="resume-duties-block"
                >
                  <h4 class="featured-subhead">Duties on my resume</h4>
                  <p
                    v-if="featuredProject.resumeRole"
                    class="experience-role resume-role-line"
                  >
                    {{ featuredProject.resumeRole }}
                  </p>
                  <ul class="project-duties">
                    <li
                      v-for="duty in featuredProject.resumeDuties"
                      :key="duty"
                    >
                      {{ duty }}
                    </li>
                  </ul>
                </div>

                <h4 class="featured-subhead">What makes it special</h4>
                <ul class="featured-highlights">
                  <li v-for="item in featuredProject.highlights" :key="item.title">
                    <strong>{{ item.title }}</strong>
                    <span>{{ item.text }}</span>
                  </li>
                </ul>

                <details class="featured-diamond">
                  <summary class="diamond-head">
                    <span class="diamond-icon" aria-hidden="true">◆</span>
                    <span class="diamond-title">
                      <h4>{{ featuredProject.diamond.title }}</h4>
                      <span class="diamond-teaser">{{
                        featuredProject.diamond.teaser
                      }}</span>
                    </span>
                    <span class="diamond-chevron" aria-hidden="true">⌄</span>
                  </summary>
                  <div class="diamond-body">
                  <p class="diamond-intro">{{ featuredProject.diamond.intro }}</p>
                  <ol class="diamond-reasons">
                    <li
                      v-for="reason in featuredProject.diamond.reasons"
                      :key="reason.title"
                    >
                      <strong>{{ reason.title }}</strong>
                      <span>{{ reason.text }}</span>
                    </li>
                  </ol>
                  <pre class="diamond-diagram">{{ featuredProject.diamond.diagram }}</pre>
                  <div class="diamond-proof">
                    <span
                      v-for="fact in featuredProject.diamond.facts"
                      :key="fact"
                      >✓ {{ fact }}</span
                    >
                  </div>
                  <a
                    class="diamond-link"
                    :href="featuredProject.diamond.contractUrl"
                    target="_blank"
                    rel="noopener noreferrer"
                    >Verify the live contract on Celo Sepolia ↗</a
                  >
                  </div>
                </details>

                <div class="featured-stack">
                  <span v-for="tech in featuredProject.stack" :key="tech">{{
                    tech
                  }}</span>
                </div>

                <div class="featured-walkthrough">
                  <p>{{ featuredProject.walkthrough }}</p>
                  <div class="featured-cta-row">
                    <a
                      class="cta-button"
                      :href="featuredProject.liveLink"
                      target="_blank"
                      rel="noopener noreferrer"
                      >Open live app →</a
                    >
                    <a
                      class="cta-button cta-button-secondary"
                      :href="featuredProject.walkthroughHref"
                      >Request a deep-dive walkthrough →</a
                    >
                  </div>
                </div>
                </div>
              </article>
              </div>

              <div class="projects-list">
                <details
                  v-for="(project, i) in projects"
                  :id="
                    project.name.includes('Brit Predictor')
                      ? 'project-britpredictor'
                      : project.name.includes('Armari')
                        ? 'project-armari'
                        : undefined
                  "
                  :key="project.name"
                  class="project-item project-item-collapsible"
                  :style="{ animationDelay: `${i * 0.1}s` }"
                >
                  <summary class="project-summary">
                    <div class="project-thumb">
                      <img
                        v-if="project.image"
                        :src="project.image"
                        :alt="project.name"
                        loading="lazy"
                      />
                      <span
                        v-else
                        class="project-thumb-fallback"
                        aria-hidden="true"
                      >
                        <svg
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          stroke-width="2"
                          stroke-linecap="round"
                          stroke-linejoin="round"
                        >
                          <path
                            d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.91a1 1 0 0 0 0-1.83Z"
                          />
                          <path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65" />
                          <path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65" />
                        </svg>
                      </span>
                    </div>
                    <div class="project-info">
                      <h3>
                        {{ project.name }}
                        <span v-if="project.status" class="project-status">{{
                          project.status
                        }}</span>
                      </h3>
                      <p v-if="project.role" class="project-role">
                        {{ project.role }}
                      </p>
                      <p class="project-teaser">
                        {{ projectTeaser(project.description) }}
                      </p>
                    </div>
                    <span class="read-more-text project-summary-cta"
                      >Read more</span
                    >
                  </summary>
                  <div class="project-expanded">
                    <p class="project-full-description">
                      {{ project.description }}
                    </p>
                    <ul
                      v-if="project.duties?.length"
                      class="project-duties"
                    >
                      <li v-for="duty in project.duties" :key="duty">
                        {{ duty }}
                      </li>
                    </ul>
                    <div class="project-links">
                      <a
                        v-if="project.githubLink"
                        :href="project.githubLink"
                        target="_blank"
                        rel="noopener noreferrer"
                        class="project-link"
                        title="View Code"
                        aria-label="View Code"
                      >
                        <svg
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          stroke-width="2"
                        >
                          <path
                            d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"
                          />
                        </svg>
                      </a>
                      <a
                        v-if="project.liveLink"
                        :href="project.liveLink"
                        target="_blank"
                        rel="noopener noreferrer"
                        class="project-link"
                        title="Live Demo"
                        aria-label="Live Demo"
                      >
                        <svg
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          stroke-width="2"
                        >
                          <path
                            d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"
                          />
                          <polyline points="15 3 21 3 21 9" />
                          <line x1="10" y1="14" x2="21" y2="3" />
                        </svg>
                      </a>
                      <a
                        v-if="project.videoLink"
                        :href="project.videoLink"
                        target="_blank"
                        rel="noopener noreferrer"
                        class="project-link"
                        title="Watch Demo Video"
                        aria-label="Watch Demo Video"
                      >
                        <svg
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          stroke-width="2"
                        >
                          <circle cx="12" cy="12" r="10" />
                          <polygon points="10 8 16 12 10 16 10 8" />
                        </svg>
                      </a>
                    </div>
                  </div>
                </details>
              </div>
            </section>

            <!-- Experience (from resume) -->
            <section
              v-else-if="activeTab === 1"
              key="experience"
              class="section"
            >
              <div class="section-title">
                <div class="main">WORK</div>
                <div class="sub">EXPERIENCE</div>
              </div>
              <p class="experience-intro">
                Jobs, hackathons, and education from my resume. See the Projects
                tab for the products I've built.
              </p>

              <div class="experience-list">
                <article
                  v-for="(job, i) in experience"
                  :key="job.company + job.role"
                  class="experience-item"
                  :style="{ animationDelay: `${i * 0.08}s` }"
                >
                  <header class="experience-header">
                    <p class="experience-kicker" v-if="job.category">
                      {{ job.category }}
                    </p>
                    <h3>{{ job.company }}</h3>
                    <p class="experience-role">
                      {{ job.role }}
                      <span class="experience-meta">· {{ job.period }}</span>
                    </p>
                    <p v-if="job.tagline" class="experience-tagline">
                      {{ job.tagline }}
                    </p>
                  </header>
                  <ul v-if="job.duties?.length" class="experience-duties">
                    <li v-for="duty in job.duties" :key="duty">{{ duty }}</li>
                  </ul>
                </article>
              </div>
            </section>

            <!-- Tech Stack Section -->
            <section v-else-if="activeTab === 3" key="stack" class="section">
              <div class="section-title">
                <div class="main">TECH</div>
                <div class="sub">STACK</div>
              </div>
              <div class="tech-categories">
                <div class="tech-category">
                  <h3>Frontend</h3>
                  <div class="tech-grid">
                    <div
                      v-for="(tech, i) in frontendStack"
                      :key="tech.name"
                      class="tech-item"
                      :style="{ animationDelay: `${i * 0.1}s` }"
                    >
                      <div class="tech-icon" :class="tech.class">
                        {{ tech.icon }}
                      </div>
                      <div class="tech-info">
                        <h4>{{ tech.name }}</h4>
                        <p>{{ tech.type }}</p>
                      </div>
                    </div>
                  </div>
                </div>
                <div class="tech-category">
                  <h3>Backend & Databases</h3>
                  <div class="tech-grid">
                    <div
                      v-for="(tech, i) in backendStack"
                      :key="tech.name"
                      class="tech-item"
                      :style="{ animationDelay: `${i * 0.1}s` }"
                    >
                      <div class="tech-icon" :class="tech.class">
                        {{ tech.icon }}
                      </div>
                      <div class="tech-info">
                        <h4>{{ tech.name }}</h4>
                        <p>{{ tech.type }}</p>
                      </div>
                    </div>
                  </div>
                </div>
                <div class="tech-category">
                  <h3>Python & data</h3>
                  <div class="tech-grid">
                    <div
                      v-for="(tech, i) in pythonStack"
                      :key="tech.name"
                      class="tech-item"
                      :style="{ animationDelay: `${i * 0.1}s` }"
                    >
                      <div class="tech-icon" :class="tech.class">
                        {{ tech.icon }}
                      </div>
                      <div class="tech-info">
                        <h4>{{ tech.name }}</h4>
                        <p>{{ tech.type }}</p>
                      </div>
                    </div>
                  </div>
                </div>
                <div class="tech-category">
                  <h3>Web3 & Blockchain</h3>
                  <div class="tech-grid">
                    <div
                      v-for="(tech, i) in web3Stack"
                      :key="tech.name"
                      class="tech-item"
                      :style="{ animationDelay: `${i * 0.1}s` }"
                    >
                      <div class="tech-icon" :class="tech.class">
                        {{ tech.icon }}
                      </div>
                      <div class="tech-info">
                        <h4>{{ tech.name }}</h4>
                        <p>{{ tech.type }}</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            <!-- Tools Section -->
            <section v-else-if="activeTab === 4" key="tools" class="section">
              <div class="section-title">
                <div class="main">DEVOPS</div>
                <div class="sub">&amp; TOOLS</div>
              </div>
              <p class="experience-intro">
                Same DevOps, cloud, and tools list as on my resume.
              </p>
              <div class="tools-grid">
                <div
                  v-for="(tool, i) in tools"
                  :key="tool.name"
                  class="tool-item"
                  :style="{ animationDelay: `${i * 0.1}s` }"
                >
                  <div class="tool-icon" :class="tool.class">
                    {{ tool.icon }}
                  </div>
                  <div class="tool-info">
                    <h4>{{ tool.name }}</h4>
                    <p>{{ tool.type }}</p>
                  </div>
                </div>
              </div>
            </section>

            <!-- Contact Section -->
            <section v-else-if="activeTab === 5" key="contact" class="section">
              <div class="section-title">
                <div class="main">LET'S WORK</div>
                <div class="sub">TOGETHER</div>
              </div>
              <div class="contact-content">
                <p class="contact-description">
                  Ready to bring your ideas to life? I'm available for freelance
                  projects, collaborations, and full-time opportunities. Let's
                  create something amazing together.
                </p>
                <div class="contact-methods">
                  <component
                    :is="method.href ? 'a' : 'div'"
                    v-for="(method, i) in contactMethods"
                    :key="method.label"
                    :href="method.href"
                    class="contact-method"
                    :class="{ static: !method.href }"
                    :style="{ animationDelay: `${i * 0.1}s` }"
                  >
                    <div class="contact-icon">
                      <span v-html="method.icon"></span>
                    </div>
                    <div class="contact-info">
                      <h4>{{ method.label }}</h4>
                      <p>{{ method.value }}</p>
                    </div>
                  </component>
                </div>
                <a class="cta-button" href="mailto:Achomaduonyinye@gmail.com"
                  >Get In Touch →</a
                >
              </div>
            </section>
          </Transition>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick, onMounted, onBeforeUnmount } from "vue";

const activeTab = ref(0);

const lightbox = ref(null);

const openLightbox = (images, index) => {
  lightbox.value = { images, index };
};

const closeLightbox = () => {
  lightbox.value = null;
};

const stepLightbox = (dir) => {
  const { images, index } = lightbox.value;
  lightbox.value = {
    images,
    index: (index + dir + images.length) % images.length,
  };
};

const onKeydown = (e) => {
  if (!lightbox.value) return;
  if (e.key === "Escape") closeLightbox();
  if (e.key === "ArrowRight") stepLightbox(1);
  if (e.key === "ArrowLeft") stepLightbox(-1);
};

// Keep the active tab in the URL hash so tabs can be linked to and the back button works
const syncTabFromHash = () => {
  const index = tabs.findIndex((t) => `#${t.id}` === window.location.hash);
  activeTab.value = index === -1 ? 0 : index;
};

const scrollPageToTop = () => {
  window.scrollTo({ top: 0, left: 0, behavior: "auto" });
  document.documentElement.scrollTop = 0;
  document.body.scrollTop = 0;
};

watch(activeTab, (index) => {
  const hash = index === 0 ? "" : `#${tabs[index].id}`;
  if (window.location.hash !== hash) {
    history.pushState(null, "", hash || window.location.pathname);
  }
  nextTick(scrollPageToTop);
  requestAnimationFrame(scrollPageToTop);
  setTimeout(scrollPageToTop, 80);
  setTimeout(scrollPageToTop, 520);
});

onMounted(() => {
  syncTabFromHash();
  window.addEventListener("popstate", syncTabFromHash);
  window.addEventListener("keydown", onKeydown);
});
onBeforeUnmount(() => {
  window.removeEventListener("popstate", syncTabFromHash);
  window.removeEventListener("keydown", onKeydown);
});

const getInitialTheme = () => {
  try {
    const saved = localStorage.getItem("theme");
    if (saved) return saved === "dark";
  } catch {}
  return !window.matchMedia?.("(prefers-color-scheme: light)").matches;
};

const isDarkMode = ref(getInitialTheme());

const toggleTheme = () => {
  isDarkMode.value = !isDarkMode.value;
  try {
    localStorage.setItem("theme", isDarkMode.value ? "dark" : "light");
  } catch {}
};

const tabs = [
  {
    id: "home",
    name: "Home",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
  },
  {
    id: "experience",
    name: "Experience",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>',
  },
  {
    id: "projects",
    name: "Projects",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.91a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></svg>',
  },
  {
    id: "stack",
    name: "Tech Stack",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/></svg>',
  },
  {
    id: "tools",
    name: "Tools",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>',
  },
  {
    id: "contact",
    name: "Contact",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>',
  },
];

const socials = [
  {
    name: "GitHub",
    link: "https://github.com/onyillto",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>',
  },
  {
  name: "Medium",
  link: "https://medium.com/@achomaduonyinye",
  icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.54 12a6.8 6.8 0 01-6.77 6.82A6.8 6.8 0 010 12a6.8 6.8 0 016.77-6.82A6.8 6.8 0 0113.54 12zM20.96 12c0 3.54-1.51 6.42-3.38 6.42-1.87 0-3.39-2.88-3.39-6.42s1.52-6.42 3.39-6.42c1.87 0 3.38 2.88 3.38 6.42M24 12c0 2.98-.75 5.38-1.67 5.38-.92 0-1.67-2.4-1.67-5.38s.75-5.38 1.67-5.38c.92 0 1.67 2.4 1.67 5.38"/></svg>',
},
  {
    name: "X",
    link: "https://x.com/OnyinyeAchomadu",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>',
  },
  {
    name: "LinkedIn",
    link: "https://www.linkedin.com/in/achomadu-onyinye20/",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>',
  },
  {
    name: "Instagram",
    link: "https://www.instagram.com/brit_teck/",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zm0 10.162a3.999 3.999 0 110-7.998 3.999 3.999 0 010 7.998zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>',
  },
];

const stats = [
  { value: "5+", label: "Years of Experience" },
  { value: "20+", label: "Projects Completed" },
  { value: "10+", label: "Happy Clients" },
];

const experience = [
  {
    category: "Professional experience",
    company: "Bloomrydes",
    role: "Lead Backend & Fullstack Engineer (Consultant)",
    period: "Aug 2021 – Present",
    tagline:
      'On-demand ride-hailing and mobility platform offering shared commuting ("9-5"), private bookings, and interstate transit in Nigeria.',
    duties: [
      'Spearheaded backend architecture overhaul from legacy systems, scaling infrastructure to support 4,000+ riders and multi-tiered mobility services ("9-5" car-sharing, private comfort rides, and interstate transit).',
      "Resolved critical payment and wallet synchronization bugs by restructuring transaction reference verification pipelines.",
      "Built and launched the web platform from scratch: new database schema, Docker containerization, and deployment on DigitalOcean.",
      "Designed the interstate ride-sharing web app UX so older users could book long-distance trips without relying on the mobile app — opening Bloomrydes to the older-generation market.",
      "Engineered migration to a dedicated private server for growing traffic and high-frequency payment processing.",
      "Integrated secure Google OAuth authentication using Passport.js and Node.js.",
      "Mentored IT software engineering interns over two years across HTML, CSS, JavaScript, and Java.",
    ],
  },
  {
    company: "Ngbukas",
    role: "Lead Fullstack Developer (Remote)",
    period: "Jan 2024 – Jan 2026",
    tagline:
      "Location-based automotive marketplace connecting car owners with vendors, mechanics, and towing services via escrow payments.",
    duties: [
      "Re-architected core codebase and UI/UX workflow, resolving architectural flaws to realign product features with business logic while optimizing development costs.",
      "Engineered a location-aware marketplace with an integrated escrow payment engine, securing multi-party transactions between car owners, vendors, mechanics, and towing services.",
      "Built an AI-driven community automotive forum with a recommendation engine that matched diagnostic discussions with nearby spare parts dealers and purchase links.",
      "Scaled platform adoption from 0 to 10,000+ users and onboarded 46+ vendors across web and mobile.",
      "Mentored junior developers and established code review standards to accelerate feature delivery.",
    ],
  },
  {
    company: "Mealport",
    role: "Lead Fullstack Engineer",
    period: "Jun 2026 – Present",
    tagline:
      "Hyper-local food delivery platform servicing restaurants and customers in Lagos.",
    duties: [
      "Architected and built the fullstack food delivery platform from 0 to 100 to rescue a stalled mobile effort, driving over ₦1,000,000+ in sales volume in its first month of launch.",
      "Engineered a cost-optimized geolocation and delivery pricing engine using OpenStreetMap/Leaflet and server-side Haversine algorithms for real-time distance-based pricing, with a tuned 1.2s debounced search to limit API calls.",
      "Integrated Paystack payment rails and custom in-app wallet infrastructure, enabling one-tap checkouts, ledger balance tracking, and multi-step UX guards for irreversible transactions.",
      "Developed a domain-constrained AI dish recommendation engine for natural-language queries (e.g. spicy options under ₦4,000), strictly bounded to active menu inventory to prevent hallucinations.",
    ],
  },
  {
    category: "Hackathons & open source",
    company: "Monad Global Hackathon",
    role: "5th Place Winner (Top 5 of 100+ applicants)",
    period: "Web3 ecosystem",
    tagline: "From the resume hackathons section.",
    duties: [
      "Competed against 100+ global development teams to build high-throughput Web3 applications on the Monad EVM ecosystem, ranking 5th overall while contributing to a Web3Bridge cohort sweep of top awards.",
    ],
  },
  {
    company: "Stellar Drips Wave Network Program",
    role: "Open Source Contributor (Seasons 2–6)",
    period: "Stellar Foundation",
    tagline: "Selected across five consecutive contribution cycles.",
    duties: [
      "Contributed core code fixes, merged pull requests, and resolved high-priority open-source repository issues across the Stellar and Soroban ecosystem.",
    ],
  },
  {
    category: "Education & intensive training",
    company: "Miva Open University",
    role: "Bachelor's Degree in Computer Science / Software Engineering",
    period: "Expected: May 2028",
    tagline: "",
    duties: [],
  },
  {
    company: "Web3Bridge Africa",
    role: "16-Week Intensive Web3 & Smart Contract Engineering Program",
    period: "Jan 2026 – Present",
    tagline: "",
    duties: [
      "Completed an intensive 16-week immersive cohort specializing in advanced Solidity smart contract architecture, EVM mechanics, security auditing, and production-grade dApp engineering.",
    ],
  },
];

const skills = [
  {
    title: "Backend: Node.js, Express, APIs",
    color: "orange",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>',
  },
  {
    title: "Frontend: React, Vue, Next.js",
    color: "lime",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>',
  },
  {
    title: "Python, stats & LLM pipelines",
    color: "purple",
    icon: '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="3"/><path d="M12 1v6m0 6v10M4.22 4.22l4.24 4.24m7.08 7.08l4.24 4.24M1 12h6m6 0h10M4.22 19.78l4.24-4.24m7.08-7.08l4.24-4.24"/></svg>',
  },
  {
    title: "Docker, DigitalOcean, Vercel",
    color: "dark",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>',
  },
  {
    title: "Solidity, Celo, Viem/Wagmi",
    color: "lime",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
  },
];

const featuredProject = {
  name: "BritHarvest",
  liveLink: "https://britharvest.store/",
  resumeRole: "Lead Smart Contract & Web3 Developer · Decentralized dApp",
  resumeDuties: [
    "Architected a decentralized escrow and farm-funding protocol on the Celo blockchain, securing agricultural investments through automated stage-based payout releases.",
    "Engineered a 3-agent commit-reveal consensus engine, utilizing SHA-256 cryptographic commit hashes to enable sealed field readings (soil pH, plant density, GPS) and prevent data copying among inspectors.",
    "Built an automated outlier diagnostic and reputation algorithm, dynamically flagging readings exceeding tolerance thresholds and automatically adjusting inspector reputation scores.",
    "Designed multi-party release security, requiring majority consensus (2-of-3 agronomists) and mandatory farmer countersignatures before executing automated smart contract escrow transfers.",
    "Developed role-based synced interfaces (RBAC) tailored for four stakeholder roles (Funders, Farmers, Landowners, Agronomists) using Next.js, TypeScript, and Viem/Wagmi.",
  ],
  tagline:
    "Verified, staged farm funding for Nigeria. Money moves only when the work is proven.",
  description:
    "My most ambitious build, and the one I care about most. Nigerian smallholder farmers grow most of the country's food but can't get credit, because lenders have no way to confirm the money reaches the field. BritHarvest fixes the trust problem instead of the money problem: funders' money sits in an on-chain escrow contract and is released one crop stage at a time, only after three independent agronomists verify the farm in person and their readings agree. Before any land is even approved, the platform automatically screens the area for nearby violent incidents, so funders know the security risk before they put in a naira.",
  highlights: [
    {
      title: "Three-agronomist verification",
      text: "Every stage is checked by a randomly drawn panel of three agronomists. None can live in the farm's district or check two stages in a row, so collusion is hard by design.",
    },
    {
      title: "Automatic security screening",
      text: "Before land is approved or anyone invests, the platform locates the farm by GPS and scans 24 months of news for kidnappings, banditry, farmer–herder clashes and insurgent attacks within 50 km. Every incident needs a date, a confirmable source and a place; repeats are merged. Fixed, explainable rules grade the area low, medium or high risk, it re-checks every two weeks while a project is live, and the report's fingerprint goes on the blockchain.",
    },
    {
      title: "Sealed readings",
      text: "Each agent submits a cryptographic fingerprint of their readings before anyone reveals, so no one can copy another agent's numbers.",
    },
    {
      title: "Checked against the farm's history",
      text: "Readings that contradict the record, like soil pH jumping overnight, are frozen for review. Outvoted agents lose reputation and their harvest bonus.",
    },
    {
      title: "Every money event on-chain",
      text: "Project openings, deposits, stage releases, cancellations and harvest settlements are written to the escrow smart contract, each with a transaction hash anyone can look up.",
    },
    {
      title: "Tamper-evident records",
      text: "Every reading, photo, signature and payment is fingerprinted and recorded, so anyone can prove it was never altered.",
    },
    {
      title: "Funders paid first",
      text: "A coded payout waterfall pays funders their principal and target return first, then agent accuracy bonuses, the platform, and the farmer's share of the surplus.",
    },
    {
      title: "Full operations console",
      text: "Admin tools for KYC reviews, disputes, pledges, escrow balances, blockchain sync with automatic retries, and a complete audit log.",
    },
  ],
  diamond: {
    title: "Why the escrow is an EIP-2535 Diamond proxy",
    teaser:
      "One permanent address for funders' money, upgradable piece by piece. Tap to see the reasoning.",
    intro:
      "Funders' money has to sit in one smart contract for a whole crop cycle, four to six months, while the platform's rules keep improving. A normal contract forces a bad choice: freeze the code forever, or move everyone's money to a new address every time it changes. I built the escrow as a Diamond so that choice never has to be made.",
    reasons: [
      {
        title: "One permanent address",
        text: "Funders, the backend and the block explorer only ever deal with a single contract address. Code can improve without ever migrating anyone's money.",
      },
      {
        title: "Upgrade one piece at a time",
        text: "The logic is split into facets: a public escrow facet (deposit, refund, claim) and an admin facet (projects, stage releases, settlement). One facet can be fixed or replaced without touching the others or the funds.",
      },
      {
        title: "Upgrades you can verify",
        text: "The Diamond Loupe lets anyone ask the contract which code handles each function, so every upgrade can be checked on-chain instead of taken on trust.",
      },
      {
        title: "Room to grow",
        text: "A single Ethereum contract is capped at 24 KB. Facets let the escrow keep adding features without hitting that ceiling.",
      },
      {
        title: "Funders' exits can't be switched off",
        text: "Only the owner (a multisig) can cut in new code or change where money goes. Pausing stops deposits and releases, but refunds and claims always keep working.",
      },
    ],
    diagram: `            ┌──────────────── Diamond (one address) ────────────────┐
 funders ──►│  EscrowFacet       deposit · refund · claim           │
            │  EscrowAdminFacet  createProject · releaseStage ·     │
 backend ──►│                    attest · settle · pause            │
            │  DiamondCut / Loupe / Ownership  upgrades, in public  │
            └───────────────────────────────────────────────────────┘
                 stage released only after 3 agronomists agree`,
    facts: [
      "25 passing contract tests",
      "Live on Celo Sepolia",
      "USDT stablecoin escrow",
      "Payout split fixed before anyone invests",
    ],
    contractUrl:
      "https://celo-sepolia.blockscout.com/address/0x69F31125289A1E6A84426473aA852c4E35ce12BE",
  },
  stack: [
    "Next.js",
    "React",
    "TypeScript",
    "Tailwind CSS",
    "Node.js",
    "ethers.js",
    "Solidity",
    "EIP-2535 Diamond",
    "Hardhat",
    "Celo",
  ],
  images: [
    {
      src: "/projects/britharvest-landing.jpg",
      caption: "Public site for funders, farmers, land owners and agronomists",
    },
    {
      src: "/projects/britharvest-admin.jpg",
      caption: "Admin overview: money pledged, held in escrow and released, and projects by stage",
    },
    {
      src: "/projects/britharvest-chain.jpg",
      caption: "Blockchain log: every escrow event with its on-chain transaction hash",
    },
    {
      src: "/projects/britharvest-security.jpg",
      caption: "Automatic security check: incidents near the farm, sourced, located and scored",
    },
  ],
  walkthrough:
    "Explore the live product at britharvest.store, or email me for a guided walkthrough of a full funding cycle — from pledge to verified stage release, with every escrow event on the blockchain explorer.",
  walkthroughHref:
    "mailto:Achomaduonyinye@gmail.com?subject=BritHarvest%20walkthrough",
};

function projectTeaser(text, max = 140) {
  if (!text || text.length <= max) return text;
  const slice = text.slice(0, max);
  const lastSpace = slice.lastIndexOf(" ");
  const trimmed = lastSpace > 80 ? slice.slice(0, lastSpace) : slice;
  return `${trimmed.trim()}…`;
}

const projects = [
  {
    name: "Brit Predictor",
    role: "Creator & Lead Python Developer · Statistical AI Engine",
    description:
      "Automated match probability and public audit pipeline across 20+ football leagues — Dixon-Coles modeling, leak-free backtests, and market-vs-model discrepancy flags.",
    image: null,
    githubLink: null,
    liveLink: "https://predict.britecknology.com/?utm_source=portfolio",
    videoLink: null,
    duties: [
      "Engineered an automated match probability engine across 20+ leagues, refining a modified Dixon-Coles goals distribution model with exponential time-decay weighting (1-year half-life) on 3+ seasons of historical match data.",
      "Designed point-in-time backtesting architecture, dynamically refitting regression models daily using strict historical boundaries to eliminate data leakage and ensure prediction integrity.",
      "Built a market discrepancy algorithm, stripping bookmaker margins to compute true implied market probabilities and flagging high-variance value opportunities where statistical predictions diverged from market odds.",
      "Integrated multi-source automated pipelines, ingesting match data (football-data.co.uk, ESPN API, FPL) and deploying LLM/AI models to extract verbatim player injury reports from international news feeds (AS, Marca, BBC).",
      "Automated real-time result verification and public audit scoring, locking pre-match calls (1, X, 2, Double Chance) before kick-off and grading predictions within minutes of full-time against live ESPN scoreboards.",
    ],
  },
  {
    name: "Armari — AI Virtual Try-On Fashion Store",
    role: "Creator & Lead Fullstack Developer · AI Virtual Try-On",
    description:
      "AI virtual try-on for a fashion store: shoppers upload a photo, frame it in a built-in drag-and-zoom cropper, and see themselves wearing a shirt in about 20 seconds — powered by the IDM-VTON diffusion model, called securely through a serverless function. Around it sits a full React + TypeScript storefront with catalogue filters by category, price, colour and size, size selection, and booking for pickup or delivery with a payment-confirmation step.",
    status: "In progress",
    image: "/projects/armari.jpg",
    githubLink: null,
    liveLink: "https://clothing-ecommerce-navy.vercel.app/",
    videoLink: "https://www.instagram.com/reel/DewZFR-NmG9/",
    duties: [
      "Built a React + TypeScript fashion storefront with catalogue filters (category, price, colour, size), size selection, and booking for pickup or delivery with a payment-confirmation step.",
      "Shipped in-browser drag-and-zoom photo cropping so shoppers frame the garment area before try-on.",
      "Integrated IDM-VTON virtual try-on through a secure serverless call; typical turnaround ~20 seconds per look.",
      "Separated heavy inference from the client so model keys and GPU workloads never ship to the browser.",
    ],
  },
  {
    name: "MealPort — Food Delivery Platform",
    role: "Lead Fullstack Engineer",
    description:
      "Full-stack food delivery platform connecting customers in Lagos to local restaurants, with distance-based delivery pricing, Paystack payments, an in-app wallet, and a vendor self-service dashboard.",
    image: "/projects/mealport.jpg",
    githubLink: null,
    liveLink: "https://order.themealport.com/",
    videoLink: null,
    duties: [
      "Calculates delivery fees by distance, using GPS auto-resolve with manual geocoding as a fallback when location lookup fails.",
      "Covers the complete order lifecycle, from restaurant discovery and checkout to vendor order management.",
      "Recommends dishes from natural-language requests, limited to what is on active menus.",
    ],
  },
  {
    name: "Vouccom — Asset Voucher Draws",
    description:
      "Next.js platform for Nigerian users to win cars and other premium assets by buying low-cost vouchers into transparent live draws, with companion iOS and Android apps.",
    status: "In testing",
    image: "/projects/vouccom.jpg",
    githubLink: null,
    liveLink: "https://vouccom.com/",
    videoLink: null,
    duties: [
      "Asset listings with draw countdowns and secure voucher checkout.",
      "Wallet top-ups and a user dashboard for tracking entries.",
      "Winner verification and handover flow.",
    ],
  },
  {
    name: "Ngbuka — Automotive Marketplace",
    role: "Lead Fullstack Developer",
    description:
      "Location-based marketplace connecting car owners with spare parts vendors, mechanics, and towing services through escrow payments, with an admin dashboard and a community forum.",
    image: "/projects/user-ngbuka.jpg",
    githubLink: "https://github.com/onyillto/ngbuka-blog-forum",
    liveLink: "https://staging-app.ngbuka.com/",
    videoLink: null,
    duties: [
      "User app: product browsing, escrow payments via Paystack, and order tracking for auto parts and services.",
      "Admin dashboard: user oversight, transaction monitoring, analytics, and content moderation.",
      "Community forum (linked on GitHub): Next.js with server-side rendering for threaded discussions.",
      "Forum API: 15+ REST and WebSocket endpoints for auth, posts, replies, likes, moderation roles, and real-time notifications.",
    ],
  },
  {
    name: "Bloomrydes — Ride-Hailing Platform",
    role: "Lead Backend & Fullstack Engineer (Consultant)",
    description:
      "Ride-hailing and mobility platform in Nigeria offering shared commuting, private bookings, and interstate transit, supporting 4,000+ riders.",
    image: null,
    githubLink: null,
    liveLink: "https://bloomrydes.com/",
    videoLink: null,
    duties: [
      "Microservices backend with separate services for users, trips, transactions, and dashboards.",
      "Trip matching, payments, and real-time tracking via WebSockets.",
      "Vue.js dashboard showing key metrics, user activity, and trip analytics.",
    ],
  },
];

const backendStack = [
  { name: "Node.js", type: "Runtime", icon: "N", class: "node" },
  { name: "Express.js", type: "REST APIs", icon: "Ex", class: "express" },
  { name: "PostgreSQL", type: "SQL database", icon: "Pg", class: "postgres" },
  { name: "MongoDB", type: "NoSQL database", icon: "M", class: "mongo" },
  { name: "Passport.js", type: "OAuth / JWT", icon: "🔐", class: "auth" },
];

const frontendStack = [
  { name: "TypeScript", type: "Typed JavaScript", icon: "TS", class: "typescript" },
  { name: "JavaScript", type: "ES6+", icon: "JS", class: "javascript" },
  { name: "React", type: "UI library", icon: "R", class: "react" },
  { name: "Next.js", type: "React framework", icon: "N", class: "next" },
  { name: "Vue.js", type: "UI framework", icon: "V", class: "vue" },
  { name: "Tailwind CSS", type: "Utility CSS", icon: "Tw", class: "tailwind" },
  { name: "Redux", type: "Client state", icon: "Rx", class: "redux" },
];

const pythonStack = [
  { name: "Python", type: "3.x", icon: "Py", class: "python" },
  { name: "Dixon–Coles", type: "Statistical modeling", icon: "Σ", class: "stats" },
  { name: "Backtesting", type: "Time-series / PIT", icon: "BT", class: "stats" },
  { name: "LLM / NLP", type: "News & injury ingest", icon: "AI", class: "llm" },
];

const web3Stack = [
  { name: "Solidity", type: "Smart contracts", icon: "S", class: "solidity" },
  { name: "Celo", type: "L2 / EVM chain", icon: "C", class: "celo" },
  { name: "Viem / Wagmi", type: "dApp clients", icon: "Vw", class: "viem" },
  { name: "Hardhat", type: "Contract tooling", icon: "H", class: "hardhat" },
  { name: "Foundry", type: "Tests & forge", icon: "F", class: "foundry" },
  { name: "EIP-2535", type: "Diamond proxy", icon: "◆", class: "diamond" },
  { name: "Soroban", type: "Stellar contracts", icon: "St", class: "stellar" },
];

const tools = [
  { name: "Docker", type: "Containerization", icon: "D", class: "docker" },
  { name: "DigitalOcean", type: "Cloud hosting", icon: "DO", class: "digitalocean" },
  { name: "Linux", type: "Server management", icon: "Lx", class: "linux" },
  { name: "Git / GitHub", type: "Version control", icon: "G", class: "git" },
  { name: "Postman", type: "API testing", icon: "P", class: "postman" },
  { name: "Vercel", type: "Frontend deploys", icon: "▲", class: "vercel" },
  { name: "Agile / Scrum", type: "Delivery process", icon: "Ag", class: "agile" },
];

const contactMethods = [
  {
    label: "Email",
    value: "Achomaduonyinye@gmail.com",
    href: "mailto:Achomaduonyinye@gmail.com",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>',
  },
  {
    label: "Phone",
    value: "+234 701 113 6719",
    href: "tel:+2347011136719",
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
  },
  {
    label: "Location",
    value: "Lagos, Nigeria",
    href: null,
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
  },
  {
    label: "Availability",
    value: "Open for Opportunities",
    href: null,
    icon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
  },
];
</script>

<style>
*,
*::before,
*::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}
</style>

<style scoped>
@import url("https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap");

.portfolio-app {
  --bg-dark: #0a0a0a;
  --app-bg: #0a0a0a;
  --bg-card: #141414;
  --nav-bg: rgba(30, 30, 30, 0.9);
  --nav-border: rgba(255, 255, 255, 0.1);
  --hover-bg: rgba(255, 255, 255, 0.1);
  --card-border: rgba(255, 255, 255, 0.1);
  --item-border: rgba(255, 255, 255, 0.05);
  --border-dashed: rgba(255, 255, 255, 0.1);

  --accent-orange: #ff6b35;
  --accent-lime: #c8ff00;
  --accent-purple: #a855f7;

  --text-primary: #ffffff;
  --text-secondary: #888888;
  --text-muted: #555555;

  font-family: "Syne", sans-serif;
  background: var(--app-bg);
  color: var(--text-primary);
  min-height: 100vh;
  overflow-x: hidden;
  transition: background-color 0.5s ease, color 0.5s ease;
}

.portfolio-app.light-mode {
  --app-bg: #f2f4f7;
  --bg-card: #ffffff;
  --nav-bg: rgba(255, 255, 255, 0.8);
  --nav-border: rgba(0, 0, 0, 0.1);
  --hover-bg: rgba(0, 0, 0, 0.05);
  --card-border: rgba(0, 0, 0, 0.1);
  --item-border: rgba(0, 0, 0, 0.05);
  --border-dashed: rgba(0, 0, 0, 0.1);

  --text-primary: #1a1a1a;
  --text-secondary: #555555;
  --text-muted: #888888;
}

.slide-enter-active,
.slide-leave-active {
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}
.slide-enter-from {
  opacity: 0;
  transform: translateX(80px);
}
.slide-leave-to {
  opacity: 0;
  transform: translateX(-80px);
}

.noise-overlay {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 9999;
  opacity: 0.03;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}

.nav-container {
  position: fixed;
  top: 24px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1000;
}

.nav-tabs {
  display: flex;
  gap: 8px;
  background: var(--nav-bg);
  backdrop-filter: blur(20px);
  padding: 8px;
  border-radius: 50px;
  border: 1px solid var(--nav-border);
  align-items: center;
}

.nav-tab {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
  color: var(--text-secondary);
}

.nav-tab:hover {
  background: var(--hover-bg);
  color: var(--text-primary);
}
.nav-tab.active {
  background: var(--text-primary);
  color: var(--app-bg);
}
.nav-tab :deep(svg) {
  width: 20px;
  height: 20px;
}

.nav-divider {
  width: 1px;
  height: 24px;
  background: var(--nav-border);
  margin: 0 4px;
}

.app-container {
  display: flex;
  min-height: 100vh;
  padding: 100px 40px 40px;
  gap: 40px;
  max-width: 1400px;
  margin: 0 auto;
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Reverse layout for non-home tabs - profile moves to right side */
.app-container.reverse-layout {
  flex-direction: row-reverse;
}

.profile-card {
  position: sticky;
  top: 100px;
  width: 340px;
  height: fit-content;
  flex-shrink: 0;
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.profile-inner {
  background: var(--bg-card);
  border-radius: 24px;
  padding: 24px;
  position: relative;
  overflow: hidden;
}

.profile-inner::before {
  content: "";
  position: absolute;
  top: -50%;
  right: -50%;
  width: 200px;
  height: 200px;
  border: 2px dashed var(--accent-orange);
  border-radius: 50%;
  opacity: 0.3;
  animation: rotate 30s linear infinite;
}

@keyframes rotate {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

.profile-image {
  width: 100%;
  height: auto;
  background: linear-gradient(135deg, var(--accent-orange), #ff8c5a);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 80px;
  font-weight: 800;
  color: var(--bg-dark);
  position: relative;
  overflow: hidden;
}

.profile-image img {
  width: 100%;
  height: auto;
  display: block;
  object-fit: cover;
}

.profile-image::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 40%;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.6), transparent);
}

.profile-name {
  font-size: 28px;
  font-weight: 700;
  text-align: center;
  margin-bottom: 8px;
  margin-top: 20px;
}

.profile-badge {
  display: flex;
  justify-content: center;
  margin-bottom: 16px;
}

.flame-icon {
  width: 32px;
  height: 32px;
  background: rgba(255, 107, 53, 0.2);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
}

.profile-bio {
  text-align: center;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.6;
  padding: 16px 0;
  border-top: 1px dashed var(--border-dashed);
}

.social-links {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 16px;
}

.social-link {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  background: rgba(255, 107, 53, 0.1);
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--accent-orange);
  transition: all 0.3s ease;
  text-decoration: none;
}

.social-link:hover {
  background: var(--accent-orange);
  color: var(--bg-dark);
  transform: translateY(-2px);
}
.social-link :deep(svg) {
  width: 18px;
  height: 18px;
}

.content-area {
  flex: 1;
  min-width: 0;
}
.sections-wrapper {
  min-height: 600px;
}

.section-title {
  margin-bottom: 40px;
}
.section-title .main {
  font-size: clamp(28px, 7vw, 64px);
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: -2px;
  line-height: 0.9;
}

.section-title .sub {
  font-size: clamp(28px, 7vw, 64px);
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: -2px;
  line-height: 0.9;
  -webkit-text-stroke: 2px var(--text-muted);
  color: transparent;
}

.hero-description {
  color: var(--text-secondary);
  font-size: 16px;
  line-height: 1.8;
  max-width: 500px;
  margin-bottom: 40px;
}

.stats-row {
  display: flex;
  gap: 40px;
  margin-bottom: 40px;
}
.stat-number {
  font-size: 48px;
  font-weight: 800;
  font-family: "Space Mono", monospace;
}
.stat-label {
  font-size: 12px;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.skill-cards {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.skill-card {
  padding: 24px;
  border-radius: 16px;
  position: relative;
  transition: all 0.4s ease;
}

.skill-card:hover {
  transform: translateY(-4px);
}
.skill-card.orange {
  background: linear-gradient(135deg, var(--accent-orange), #ff8c5a);
}
.skill-card.lime {
  background: linear-gradient(135deg, var(--accent-lime), #a8d900);
}
.skill-card.purple {
  background: linear-gradient(135deg, var(--accent-purple), #c084fc);
}
.skill-card.dark {
  background: var(--bg-card);
  border: 1px solid var(--card-border);
}

.skill-card :deep(.skill-icon) {
  display: block;
  width: 40px;
  height: 40px;
  margin-bottom: 16px;
}
.skill-card :deep(.skill-icon svg) {
  width: 100%;
  height: 100%;
}
.skill-card.orange :deep(.skill-icon),
.skill-card.lime :deep(.skill-icon) {
  color: var(--bg-dark);
}
.skill-card.purple :deep(.skill-icon) {
  color: white;
}
.skill-card.dark :deep(.skill-icon) {
  color: var(--accent-orange);
}

.skill-card h3 {
  font-size: 14px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--bg-dark);
}
.skill-card.dark h3 {
  color: var(--text-primary);
}
.skill-card.purple h3 {
  color: white;
}

.skill-card .arrow {
  position: absolute;
  bottom: 16px;
  right: 16px;
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: rgba(0, 0, 0, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--bg-dark);
}

.skill-card.dark .arrow {
  background: var(--hover-bg);
  color: var(--text-primary);
}
.skill-card.purple .arrow {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

.experience-intro {
  color: var(--text-secondary);
  font-size: 15px;
  line-height: 1.6;
  max-width: 52ch;
  margin: -16px 0 28px;
}

.experience-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.experience-item {
  background: var(--bg-card);
  border: 1px solid var(--item-border);
  border-radius: 18px;
  padding: 22px 24px;
  animation: fadeInUp 0.5s ease forwards;
  opacity: 0;
}

.experience-kicker {
  font-family: "Space Mono", monospace;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  color: var(--accent-orange);
  margin-bottom: 8px;
}

.experience-header h3 {
  font-size: 22px;
  font-weight: 800;
  letter-spacing: -0.5px;
  margin-bottom: 4px;
}

.experience-role {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.experience-meta {
  font-weight: 500;
  color: var(--text-secondary);
}

.experience-tagline {
  font-size: 14px;
  color: var(--text-secondary);
  line-height: 1.55;
  margin-bottom: 14px;
  padding-bottom: 14px;
  border-bottom: 1px dashed var(--border-dashed);
}

.experience-duties {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin: 0;
  padding: 0;
}

.experience-duties li {
  position: relative;
  padding-left: 18px;
  font-size: 14px;
  line-height: 1.6;
  color: var(--text-secondary);
}

.experience-duties li::before {
  content: "▸";
  position: absolute;
  left: 0;
  color: var(--accent-lime);
  font-weight: 700;
}

.resume-duties-block {
  margin-bottom: 24px;
}

.resume-role-line {
  margin-bottom: 12px;
  font-size: 14px;
}

.projects-resume-note {
  font-size: 14px;
  color: var(--text-secondary);
  line-height: 1.6;
  margin: 0 0 12px;
  max-width: 48ch;
}

.projects-list-heading {
  font-size: 14px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--text-secondary);
  margin: 8px 0 20px;
}

.project-role {
  font-size: 13px;
  font-weight: 600;
  color: var(--accent-orange);
  margin: 4px 0 6px;
}

.project-duties {
  list-style: none;
  margin: 0 0 16px;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.project-duties li {
  position: relative;
  padding-left: 16px;
  font-size: 13px;
  line-height: 1.55;
  color: var(--text-secondary);
}

.project-duties li::before {
  content: "▸";
  position: absolute;
  left: 0;
  color: var(--accent-lime);
  font-weight: 700;
}

.projects-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.project-read-more {
  margin-top: 8px;
  border-radius: 14px;
  border: 1px solid var(--item-border);
  background: rgba(255, 255, 255, 0.02);
}

.project-read-more > summary {
  list-style: none;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 14px 18px;
  cursor: pointer;
  font-weight: 700;
  font-size: 14px;
  color: var(--accent-orange);
  user-select: none;
}

.project-read-more > summary::-webkit-details-marker {
  display: none;
}

.project-read-more[open] > summary .read-more-chevron {
  transform: rotate(180deg);
}

.read-more-chevron {
  transition: transform 0.25s ease;
}

.featured-read-more {
  margin-top: 20px;
}

.resume-project-index {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 28px;
}

.resume-project-chip {
  font-family: "Space Mono", monospace;
  font-size: 12px;
  font-weight: 700;
  padding: 10px 16px;
  border-radius: 999px;
  border: 1px solid var(--accent-lime);
  color: var(--accent-lime);
  text-decoration: none;
  background: rgba(200, 255, 0, 0.06);
  transition:
    background 0.2s ease,
    transform 0.2s ease;
}

.resume-project-chip:hover {
  background: rgba(200, 255, 0, 0.14);
  transform: translateY(-1px);
}

.read-more-body {
  padding: 0 4px 4px;
}

.project-item {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 20px;
  background: var(--bg-card);
  border-radius: 16px;
  border: 1px solid var(--item-border);
  transition: all 0.4s ease;
  animation: fadeInUp 0.5s ease forwards;
  opacity: 0;
}

.project-item-collapsible {
  display: block;
  padding: 0;
  overflow: hidden;
}

.project-item-collapsible > summary {
  list-style: none;
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 20px;
  cursor: pointer;
}

.project-item-collapsible > summary::-webkit-details-marker {
  display: none;
}

.project-item-collapsible[open] > summary {
  border-bottom: 1px solid var(--item-border);
}

.project-item-collapsible[open] .project-teaser {
  display: none;
}

.project-item-collapsible[open] .project-summary-cta::after {
  content: " · Show less";
}

.project-summary-cta {
  flex-shrink: 0;
  font-size: 13px;
  font-weight: 700;
  color: var(--accent-orange);
  white-space: nowrap;
}

.project-teaser {
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.5;
}

.project-expanded {
  padding: 16px 20px 20px;
}

.project-full-description {
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.7;
  margin-bottom: 16px;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.project-item-collapsible:hover {
  border-color: var(--accent-orange);
}

.project-item:not(.project-item-collapsible):hover {
  border-color: var(--accent-orange);
  transform: translateX(8px);
}

.project-thumb {
  width: 100px;
  height: 70px;
  border-radius: 8px;
  flex-shrink: 0;
  background-color: var(--app-bg);
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.project-thumb-fallback {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
  color: var(--accent-lime);
  background: rgba(200, 255, 0, 0.08);
}

.project-thumb-fallback svg {
  width: 32px;
  height: 32px;
}

.project-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
}

.project-item:hover .project-thumb img {
  transform: scale(1.1);
}

.project-info {
  flex: 1;
  min-width: 0;
}
.project-info h3 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 4px;
}
.project-status {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  vertical-align: middle;
  margin-left: 8px;
  padding: 3px 10px;
  border-radius: 50px;
  font-family: "Space Mono", monospace;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: #f5b400;
  background: rgba(245, 180, 0, 0.12);
  border: 1px solid rgba(245, 180, 0, 0.4);
}

.project-status::before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  animation: pulse 1.6s ease-in-out infinite;
}

@keyframes pulse {
  50% {
    opacity: 0.3;
  }
}

.project-info p {
  color: var(--text-secondary);
  font-size: 14px;
}

.project-links {
  display: flex;
  gap: 8px;
  margin-right: 12px;
}

.project-link {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: var(--item-border);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-secondary);
  transition: all 0.3s ease;
  text-decoration: none;
}

.project-link:hover {
  background: var(--accent-orange);
  color: var(--bg-dark);
  transform: scale(1.1);
}

.project-link svg {
  width: 18px;
  height: 18px;
}

.project-arrow {
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-secondary);
  font-size: 20px;
  transition: all 0.3s ease;
}

.project-item:hover .project-arrow {
  color: var(--accent-orange);
  transform: translateX(4px);
}

.project-notice {
  background: rgba(255, 107, 53, 0.1);
  border: 1px solid rgba(255, 107, 53, 0.3);
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 24px;
  display: flex;
  gap: 12px;
  align-items: flex-start;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.5;
}

.tech-categories {
  display: flex;
  flex-direction: column;
  gap: 32px;
}
.tech-category h3 {
  font-size: 14px;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 2px;
  margin-bottom: 16px;
}
.tech-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.tech-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 16px 20px;
  background: var(--bg-card);
  border-radius: 12px;
  border: 1px solid var(--item-border);
  transition: all 0.3s ease;
  animation: fadeInUp 0.5s ease forwards;
  opacity: 0;
}

.tech-item:hover {
  border-color: var(--accent-orange);
  background: rgba(255, 107, 53, 0.05);
}

.tech-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 700;
  color: white;
}

.tech-icon.node {
  background: linear-gradient(135deg, #68a063, #3c873a);
}
.tech-icon.express {
  background: #000;
}
.tech-icon.mongo {
  background: linear-gradient(135deg, #4db33d, #3fa037);
}
.tech-icon.postgres {
  background: linear-gradient(135deg, #336791, #2f5b8a);
}
.tech-icon.auth {
  background: linear-gradient(135deg, #fbbf24, #f59e0b);
}
.tech-icon.javascript {
  background: linear-gradient(135deg, #f7df1e, #e5cd00);
  color: #000;
}
.tech-icon.typescript {
  background: linear-gradient(135deg, #3178c6, #235a97);
}
.tech-icon.next {
  background: #000;
}
.tech-icon.vue {
  background: linear-gradient(135deg, #42b883, #35495e);
}
.tech-icon.react {
  background: linear-gradient(135deg, #61dafb, #21a9d8);
  color: #000;
}
.tech-icon.tailwind {
  background: linear-gradient(135deg, #38bdf8, #0ea5e9);
}
.tech-icon.solidity {
  background: linear-gradient(135deg, #363636, #656565);
}
.tech-icon.foundry {
  background: linear-gradient(135deg, #ff6b35, #ff9f43);
}
.tech-icon.hardhat {
  background: linear-gradient(135deg, #fff04d, #f0d800);
  color: #000;
}
.tech-icon.remix {
  background: linear-gradient(135deg, #2f6fd1, #1e4f9e);
}
.tech-icon.redux {
  background: linear-gradient(135deg, #764abc, #593d88);
}
.tech-icon.python {
  background: linear-gradient(135deg, #3776ab, #ffd43b);
  color: #1a1a1a;
}
.tech-icon.stats {
  background: linear-gradient(135deg, #0ea5e9, #0369a1);
}
.tech-icon.llm {
  background: linear-gradient(135deg, #a855f7, #7c3aed);
}
.tech-icon.celo {
  background: linear-gradient(135deg, #35d07f, #1f8a54);
  color: #0a0a0a;
}
.tech-icon.viem {
  background: linear-gradient(135deg, #ff6b35, #ff9f43);
}
.tech-icon.diamond {
  background: linear-gradient(135deg, #a855f7, #6d28d9);
}
.tech-icon.stellar {
  background: linear-gradient(135deg, #08b5e5, #0a2540);
}

.tech-info h4 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 2px;
}
.tech-info p {
  font-size: 12px;
  color: var(--text-secondary);
}

.tools-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.tool-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px;
  background: var(--bg-card);
  border-radius: 16px;
  border: 1px solid var(--item-border);
  transition: all 0.3s ease;
  animation: fadeInUp 0.5s ease forwards;
  opacity: 0;
}

.tool-item:hover {
  transform: translateY(-2px);
  border-color: var(--card-border);
}

.tool-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: 700;
  color: white;
}

.tool-icon.git {
  background: #f05032;
}
.tool-icon.docker {
  background: #2496ed;
}
.tool-icon.gcloud {
  background: linear-gradient(135deg, #4285f4, #34a853, #fbbc05, #ea4335);
}
.tool-icon.vscode {
  background: #007acc;
}
.tool-icon.postman {
  background: #ff6c37;
}
.tool-icon.swagger {
  background: #85ea2d;
  color: #000;
}
.tool-icon.jenkins {
  background: linear-gradient(135deg, #d33833, #ef3d3d);
}
.tool-icon.digitalocean {
  background: #0080ff;
}
.tool-icon.vercel {
  background: #111;
}
.tool-icon.linux {
  background: linear-gradient(135deg, #fcc624, #333);
}
.tool-icon.agile {
  background: linear-gradient(135deg, #ff6b35, #c8ff00);
  color: #0a0a0a;
}

.tool-info h4 {
  font-size: 16px;
  font-weight: 600;
}
.tool-info p {
  font-size: 13px;
  color: var(--text-secondary);
}

.contact-content {
  max-width: 600px;
}
.contact-description {
  color: var(--text-secondary);
  font-size: 18px;
  line-height: 1.8;
  margin-bottom: 40px;
}
.contact-methods {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-bottom: 40px;
}

.contact-method {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px 24px;
  background: var(--bg-card);
  border-radius: 16px;
  border: 1px solid var(--item-border);
  transition: all 0.3s ease;
  text-decoration: none;
  color: inherit;
  animation: fadeInUp 0.5s ease forwards;
  opacity: 0;
}

.contact-method:not(.static):hover {
  border-color: var(--accent-orange);
  transform: translateX(8px);
}

.contact-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: rgba(255, 107, 53, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--accent-orange);
  flex-shrink: 0;
}

.contact-icon :deep(svg) {
  width: 24px;
  height: 24px;
}

.contact-info {
  flex: 1;
  min-width: 0;
}

.contact-info h4 {
  font-size: 14px;
  color: var(--text-secondary);
  margin-bottom: 4px;
}
.contact-info p {
  font-size: 16px;
  font-weight: 600;
  word-break: break-word;
}

.cta-button {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 16px 32px;
  background: var(--accent-orange);
  color: var(--bg-dark);
  border: none;
  border-radius: 50px;
  font-size: 16px;
  font-weight: 700;
  font-family: "Syne", sans-serif;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
  text-decoration: none;
}

.cta-button:hover {
  transform: scale(1.05);
  box-shadow: 0 10px 40px rgba(255, 107, 53, 0.3);
}

/* Featured project */
.featured-project {
  background: var(--bg-card);
  border: 1px solid rgba(200, 255, 0, 0.35);
  border-radius: 24px;
  padding: 28px;
  margin-bottom: 32px;
  position: relative;
  overflow: hidden;
  animation: fadeInUp 0.5s ease forwards;
}

.featured-project::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 4px;
  background: linear-gradient(90deg, var(--accent-lime), var(--accent-orange));
}

.featured-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}

.badge {
  font-family: "Space Mono", monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 1px;
  padding: 6px 12px;
  border-radius: 50px;
  border: 1px solid var(--card-border);
  color: var(--text-secondary);
}

.badge-flagship {
  background: var(--accent-lime);
  border-color: var(--accent-lime);
  color: var(--bg-dark);
  font-weight: 700;
}

.featured-name {
  font-size: clamp(28px, 4vw, 40px);
  font-weight: 800;
  letter-spacing: -1px;
  line-height: 1.1;
}

.featured-tagline {
  color: var(--text-secondary);
  font-size: 16px;
  margin: 8px 0 12px;
}

.featured-live-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: "Space Mono", monospace;
  font-size: 14px;
  font-weight: 600;
  color: var(--accent-lime);
  text-decoration: none;
  margin-bottom: 24px;
  transition: opacity 0.2s ease;
}

.featured-live-link:hover {
  opacity: 0.85;
  text-decoration: underline;
}

.featured-gallery {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}

.gallery-shot {
  position: relative;
  border: 1px solid var(--item-border);
  border-radius: 12px;
  overflow: hidden;
  padding: 0;
  background: var(--app-bg);
  cursor: zoom-in;
  aspect-ratio: 16 / 9;
}

.gallery-shot.main {
  grid-column: 1 / -1;
}

.gallery-shot img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top;
  display: block;
  transition: transform 0.4s ease;
}

.gallery-shot:hover img {
  transform: scale(1.03);
}

.gallery-caption {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 24px 12px 10px;
  font-size: 12px;
  text-align: left;
  color: #fff;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.75), transparent);
}

.featured-description {
  color: var(--text-secondary);
  font-size: 15px;
  line-height: 1.8;
  margin-bottom: 24px;
}

.featured-subhead {
  font-size: 14px;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--text-secondary);
  margin-bottom: 16px;
}

.featured-highlights {
  list-style: none;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}

.featured-highlights li {
  padding: 16px;
  border-radius: 12px;
  border: 1px solid var(--item-border);
  background: var(--app-bg);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.featured-highlights li:last-child:nth-child(odd) {
  grid-column: 1 / -1;
}

.featured-highlights strong {
  font-size: 15px;
}

.featured-highlights span {
  color: var(--text-secondary);
  font-size: 13px;
  line-height: 1.6;
}

.featured-stack {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 24px;
}

.featured-stack span {
  font-family: "Space Mono", monospace;
  font-size: 12px;
  padding: 6px 12px;
  border-radius: 8px;
  background: var(--hover-bg);
}

.featured-walkthrough {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 16px;
  padding: 20px;
  border-radius: 16px;
  border: 1px dashed var(--accent-orange);
  background: rgba(255, 107, 53, 0.06);
}

.featured-walkthrough p {
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.7;
}

.featured-cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.cta-button-secondary {
  background: transparent;
  color: var(--text-primary);
  border: 2px solid var(--accent-orange);
}

.cta-button-secondary:hover {
  background: rgba(255, 107, 53, 0.12);
  box-shadow: none;
}

.featured-diamond {
  padding: 20px 24px;
  border-radius: 16px;
  margin-bottom: 24px;
  border: 1px solid rgba(168, 85, 247, 0.45);
  background: linear-gradient(
    135deg,
    rgba(168, 85, 247, 0.12),
    rgba(168, 85, 247, 0.02)
  );
}

.diamond-head {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  list-style: none;
}

.diamond-head::-webkit-details-marker {
  display: none;
}

.diamond-title {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.diamond-teaser {
  color: var(--text-secondary);
  font-size: 13px;
}

.diamond-chevron {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: 1px solid var(--accent-purple);
  color: var(--accent-purple);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  line-height: 1;
  padding-bottom: 6px;
  flex-shrink: 0;
  transition: transform 0.3s ease;
}

.featured-diamond[open] .diamond-chevron {
  transform: rotate(180deg);
  padding-bottom: 0;
  padding-top: 6px;
}

.diamond-head:hover .diamond-chevron {
  background: rgba(168, 85, 247, 0.15);
}

.featured-diamond[open] .diamond-teaser {
  display: none;
}

.diamond-body {
  margin-top: 16px;
  animation: fadeInUp 0.35s ease;
}

.diamond-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: var(--accent-purple);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.diamond-head h4 {
  font-size: 18px;
  font-weight: 700;
}

.diamond-intro {
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.7;
  margin-bottom: 16px;
}

.diamond-reasons {
  list-style: none;
  counter-reset: reason;
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 20px;
}

.diamond-reasons li {
  counter-increment: reason;
  display: grid;
  grid-template-columns: 28px 1fr;
  column-gap: 12px;
  row-gap: 2px;
}

.diamond-reasons li::before {
  content: counter(reason);
  grid-row: span 2;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  border: 1px solid var(--accent-purple);
  color: var(--accent-purple);
  font-family: "Space Mono", monospace;
  font-size: 13px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.diamond-reasons strong {
  font-size: 15px;
}

.diamond-reasons span {
  color: var(--text-secondary);
  font-size: 13px;
  line-height: 1.6;
}

.diamond-diagram {
  font-family: "Space Mono", monospace;
  font-size: 11px;
  line-height: 1.5;
  color: var(--text-secondary);
  background: var(--app-bg);
  border: 1px solid var(--item-border);
  border-radius: 12px;
  padding: 16px;
  overflow-x: auto;
  margin-bottom: 16px;
}

.diamond-proof {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  margin-bottom: 16px;
  font-size: 13px;
  color: var(--text-primary);
}

.diamond-link {
  display: inline-block;
  color: var(--accent-purple);
  font-weight: 700;
  font-size: 14px;
  text-decoration: none;
  border-bottom: 1px solid currentColor;
}

.diamond-link:hover {
  color: var(--accent-orange);
}

/* Lightbox */
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 2000;
  background: rgba(0, 0, 0, 0.88);
  backdrop-filter: blur(6px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px 64px;
}

.lightbox-figure {
  max-width: 1200px;
  width: 100%;
}

.lightbox-figure img {
  width: 100%;
  max-height: 80vh;
  object-fit: contain;
  border-radius: 12px;
  display: block;
}

.lightbox-figure figcaption {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  margin-top: 12px;
  color: #ddd;
  font-size: 14px;
}

.lightbox-figure figcaption span {
  font-family: "Space Mono", monospace;
  color: #888;
  flex-shrink: 0;
}

.lightbox-close,
.lightbox-nav {
  position: absolute;
  border: none;
  background: rgba(255, 255, 255, 0.1);
  color: #fff;
  border-radius: 50%;
  width: 44px;
  height: 44px;
  font-size: 22px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.lightbox-close:hover,
.lightbox-nav:hover {
  background: var(--accent-orange);
}

.lightbox-close {
  top: 20px;
  right: 20px;
  font-size: 18px;
}

.lightbox-nav.prev {
  left: 12px;
}

.lightbox-nav.next {
  right: 12px;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.25s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* Mobile Responsive */
@media (max-width: 1024px) {
  .featured-project {
    padding: 20px;
  }

  .featured-highlights {
    grid-template-columns: 1fr;
  }

  .featured-gallery {
    gap: 8px;
  }

  .featured-gallery .gallery-shot:not(.main) .gallery-caption {
    display: none;
  }

  .lightbox {
    padding: 16px;
  }

  .lightbox-nav {
    top: auto;
    bottom: 20px;
  }

  .app-container {
    flex-direction: column;
    padding: 100px 20px 40px;
  }

  /* On mobile, profile goes to bottom for non-home tabs */
  .app-container.reverse-layout {
    flex-direction: column;
  }

  .app-container.reverse-layout .profile-card {
    order: 2;
  }

  .app-container.reverse-layout .content-area {
    order: 1;
  }

  .profile-card {
    position: relative;
    top: 0;
    width: 100%;
    max-width: 400px;
    margin: 0 auto;
  }

  .skill-cards,
  .tech-grid,
  .tools-grid {
    grid-template-columns: 1fr;
  }
  .stats-row {
    flex-wrap: wrap;
    gap: 24px;
  }

  .contact-method {
    padding: 16px;
  }

  .project-item {
    flex-direction: column;
    align-items: flex-start;
  }

  .project-thumb {
    width: 100%;
    height: 140px;
  }
}
</style>
