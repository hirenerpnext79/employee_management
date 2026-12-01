<template>
  <div class="custom-page-wrapper">
    <transition name="page-fade" mode="out-in">
      <div v-if="loading" class="loading-state" key="loading">
        <div class="spinner"></div>
        <p>Loading...</p>
      </div>
      
      <div v-else-if="selectedPage" class="active-page-view" :key="selectedPage.name" :style="pageDynamicStyles">
      <!-- Deactivation Administrative Restriction Gate -->
      <div v-if="isDeactivated || selectedPage?.is_deactivated" class="page-deactivated-gate">
        <div class="deactivated-card">
          <!-- Top administrative accent bar -->
          <div class="card-accent-bar deact-accent-bar"></div>

          <!-- Administrative Shield Badge -->
          <div class="deact-icon-badge-wrapper">
            <div class="deact-icon-badge">
              <svg xmlns="http://www.w3.org/2000/svg" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                <line x1="4.93" y1="4.93" x2="19.07" y2="19.07"></line>
              </svg>
            </div>
          </div>

          <!-- Administrative Restricted Tag -->
          <div class="deact-restricted-tag">
            <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 15h2v-2h-2v2zm0-4h2V7h-2v6z"/>
            </svg>
            <span>Administrative Restriction</span>
          </div>

          <!-- Page Title -->
          <h2 class="deact-title">{{ selectedPage?.title || selectedPage?.name || 'Access Restricted' }}</h2>

          <!-- Administrative Notice Box -->
          <div class="deact-notice-box">
            <svg class="deact-notice-icon" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"></circle>
              <line x1="12" y1="8" x2="12" y2="12"></line>
              <line x1="12" y1="16" x2="12.01" y2="16"></line>
            </svg>
            <p class="deact-message-text">
              {{ selectedPage?.deactivation_message || 'This page is currently inactive. Please contact your administrator.' }}
            </p>
          </div>

          <!-- Back to Home Link -->
          <div class="card-footer-links">
            <a href="#/" class="back-home-link">
              <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"></line>
                <polyline points="12 19 5 12 12 5"></polyline>
              </svg>
              <span>Return to Home</span>
            </a>
          </div>
        </div>
      </div>

      <!-- Password Login Gate -->
      <div v-else-if="isProtected && !isAuthorized" class="page-password-gate">
        <div class="password-card">
          <!-- Top decorative gradient line -->
          <div class="card-accent-bar"></div>

          <!-- Lock Icon Badge with glowing ambient halo -->
          <div class="lock-icon-badge-wrapper">
            <div class="lock-icon-badge">
              <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
              </svg>
            </div>
          </div>

          <!-- Restricted Tag -->
          <div class="restricted-tag">
            <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 15h2v-2h-2v2zm0-4h2V7h-2v6z"/>
            </svg>
            <span>Protected Page</span>
          </div>

          <!-- Title -->
          <h2 class="password-title">{{ selectedPage?.title || selectedPage?.name || 'Protected Content' }}</h2>
          <p class="password-desc">{{ passwordScreenDesc }}</p>

          <!-- Error Alert -->
          <transition name="alert-fade">
            <div v-if="passwordError" class="password-error-alert">
              <svg class="error-alert-icon" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="12" y1="8" x2="12" y2="12"></line>
                <line x1="12" y1="16" x2="12.01" y2="16"></line>
              </svg>
              <span>{{ passwordError }}</span>
            </div>
          </transition>

          <!-- Login Form -->
          <form @submit.prevent="submitPassword" class="password-form">
            <!-- Username / Email Input (Always required) -->
            <div class="password-input-group">
              <span class="input-left-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                  <circle cx="12" cy="7" r="4"></circle>
                </svg>
              </span>
              <input
                type="text"
                v-model="enteredUsername"
                placeholder="Enter email or username"
                class="password-field"
                autofocus
                required
              />
            </div>

            <!-- Password Input (Always required) -->
            <div class="password-input-group">
              <span class="input-left-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                  <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                </svg>
              </span>
              <input
                :type="showPassword ? 'text' : 'password'"
                v-model="enteredPassword"
                :placeholder="passwordPlaceholder"
                class="password-field"
                required
              />
              <button 
                type="button" 
                class="eye-toggle-btn" 
                @click="showPassword = !showPassword" 
                :title="showPassword ? 'Hide password' : 'Show password'"
                tabindex="-1"
              >
                <svg v-if="!showPassword" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"></path>
                  <circle cx="12" cy="12" r="3"></circle>
                </svg>
                <svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"></path>
                  <path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"></path>
                  <path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"></path>
                  <line x1="2" y1="2" x2="22" y2="22"></line>
                </svg>
              </button>
            </div>

            <button type="submit" class="password-submit-btn" :disabled="authenticating">
              <span v-if="!authenticating" class="btn-inner">
                <span>{{ submitButtonText }}</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                  <line x1="5" y1="12" x2="19" y2="12"></line>
                  <polyline points="12 5 19 12 12 19"></polyline>
                </svg>
              </span>
              <span v-else class="btn-spinner-wrap">
                <span class="password-spinner"></span>
                <span>Verifying...</span>
              </span>
            </button>
          </form>

          <!-- Back Link -->
          <div class="card-footer-links">
            <a href="#/" class="back-home-link">
              <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"></line>
                <polyline points="12 19 5 12 12 5"></polyline>
              </svg>
              <span>Return to Home</span>
            </a>
          </div>
        </div>
      </div>

      <div 
        v-else 
        class="hns-full-page-wrapper"
        :class="{ 'has-top-sticky-banner': hasValidPageTitle }"
        :style="{
          '--hns-top-sticky-banner-height': hasValidPageTitle ? `${topStickyBannerHeight || 70}px` : '0px'
        }"
      >
        <!-- Full-Width Sticky Page Title Banner on Page Top (With User Info & Logout) -->
        <header 
          v-if="hasValidPageTitle" 
          id="page-top-sticky-banner"
          ref="topStickyBannerRef"
          class="hns-top-sticky-banner" 
          :style="{ 
            backgroundColor: selectedPage?.group_title_color || '#1e3a8a' 
          }"
        >
          <div class="hns-top-banner-content">
            <div class="hns-top-banner-spacer"></div>
            <h1 class="hns-top-sticky-title">{{ displayPageTitle }}</h1>
            <div class="hns-top-banner-user-wrap">
              <div v-if="hasActiveSession" class="banner-user-section" ref="bannerUserDropdownRef">
                <div class="user-account-dropdown-wrapper">
                  <button
                    type="button"
                    class="user-round-avatar-btn"
                    :class="{ 'is-active': isUserDropdownOpen }"
                    @click.stop="toggleUserDropdown"
                    :title="'Account (' + loggedInUserDisplayText + ')'"
                    aria-label="User Account Menu"
                    :aria-expanded="isUserDropdownOpen"
                  >
                    <div class="avatar-icon-circle">
                      <svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                        <circle cx="12" cy="7" r="4"></circle>
                      </svg>
                    </div>
                    <span class="avatar-online-dot" title="Active"></span>
                  </button>

                  <transition name="user-dropdown-pop">
                    <div v-if="isUserDropdownOpen" class="user-account-dropdown-menu" @click.stop>
                      <div class="dropdown-caret-arrow"></div>

                      <!-- 1. User Header Card -->
                      <div class="dropdown-user-card">
                        <div class="dropdown-card-avatar">
                          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                            <circle cx="12" cy="7" r="4"></circle>
                          </svg>
                        </div>
                        <div class="dropdown-card-text">
                          <div class="dropdown-card-status">
                            <span class="status-green-dot"></span>
                            <span>Signed In</span>
                          </div>
                          <div class="dropdown-card-username" :title="loggedInUserDisplayText">
                            {{ loggedInUserDisplayText }}
                          </div>
                        </div>
                      </div>

                      <div class="dropdown-menu-divider"></div>

                      <!-- 2. Overall Feedback -->
                      <button type="button" class="dropdown-menu-item-row feedback-row" @click="handleOverallFeedbackClick">
                        <div class="item-icon-circle feedback-icon">
                          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                            <path d="M12 7v2"></path>
                            <path d="M12 13h.01"></path>
                          </svg>
                        </div>
                        <span class="item-headline">Overall Feedback</span>
                        <svg class="item-chevron" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                          <polyline points="9 18 15 12 9 6"></polyline>
                        </svg>
                      </button>

                      <div class="dropdown-menu-divider"></div>

                      <!-- 3. Logout Button -->
                      <button type="button" class="dropdown-menu-item-row logout-row" @click="handleDropdownLogout">
                        <div class="item-icon-circle logout-icon">
                          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
                            <polyline points="16 17 21 12 16 7"></polyline>
                            <line x1="21" y1="12" x2="9" y2="12"></line>
                          </svg>
                        </div>
                        <span class="item-headline logout-text">Logout</span>
                        <svg class="item-chevron logout-chevron" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                          <polyline points="9 18 15 12 9 6"></polyline>
                        </svg>
                      </button>
                    </div>
                  </transition>
                </div>
              </div>
            </div>
          </div>
        </header>

        <div class="hns-page-container" :class="{ 'mobile-drawer-active': isMobileDrawerOpen, 'is-sidebar-hidden-active': isSidebarHidden }" @click="handleHtmlClick" style="display: flex; flex-direction: column;">
          <!-- Fallback Logged-in User Bar (Only when no top sticky banner is present) -->
        <div v-if="hasActiveSession && !hasValidPageTitle" class="logged-in-user-bar">
          <div class="fallback-user-bar-left">
            <span class="fallback-user-bar-label">Portal</span>
          </div>
          <div class="user-account-dropdown-wrapper" ref="fallbackUserDropdownRef">
            <button
              type="button"
              class="user-round-avatar-btn fallback-avatar-btn"
              :class="{ 'is-active': isFallbackUserDropdownOpen }"
              @click.stop="toggleFallbackUserDropdown"
              :title="'Account (' + loggedInUserDisplayText + ')'"
              aria-label="User Account Menu"
              :aria-expanded="isFallbackUserDropdownOpen"
            >
              <div class="avatar-icon-circle">
                <svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                  <circle cx="12" cy="7" r="4"></circle>
                </svg>
              </div>
              <span class="avatar-online-dot" title="Active"></span>
            </button>

            <transition name="user-dropdown-pop">
              <div v-if="isFallbackUserDropdownOpen" class="user-account-dropdown-menu" @click.stop>
                <div class="dropdown-caret-arrow"></div>

                <!-- 1. User Header Card -->
                <div class="dropdown-user-card">
                  <div class="dropdown-card-avatar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                      <circle cx="12" cy="7" r="4"></circle>
                    </svg>
                  </div>
                  <div class="dropdown-card-text">
                    <div class="dropdown-card-status">
                      <span class="status-green-dot"></span>
                      <span>Signed In</span>
                    </div>
                    <div class="dropdown-card-username" :title="loggedInUserDisplayText">
                      {{ loggedInUserDisplayText }}
                    </div>
                  </div>
                </div>

                <div class="dropdown-menu-divider"></div>

                <!-- 2. Overall Feedback -->
                <button type="button" class="dropdown-menu-item-row feedback-row" @click="handleOverallFeedbackClick">
                  <div class="item-icon-circle feedback-icon">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                      <path d="M12 7v2"></path>
                      <path d="M12 13h.01"></path>
                    </svg>
                  </div>
                  <span class="item-headline">Overall Feedback</span>
                  <svg class="item-chevron" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="9 18 15 12 9 6"></polyline>
                  </svg>
                </button>

                <div class="dropdown-menu-divider"></div>

                <!-- 3. Logout Button -->
                <button type="button" class="dropdown-menu-item-row logout-row" @click="handleDropdownLogout">
                  <div class="item-icon-circle logout-icon">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
                      <polyline points="16 17 21 12 16 7"></polyline>
                      <line x1="21" y1="12" x2="9" y2="12"></line>
                    </svg>
                  </div>
                  <span class="item-headline logout-text">Logout</span>
                  <svg class="item-chevron logout-chevron" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="9 18 15 12 9 6"></polyline>
                  </svg>
                </button>
              </div>
            </transition>
          </div>
        </div>
        <!-- Video Section -->
        <div v-if="embedUrl" class="video-section">
          <iframe 
            :src="embedUrl" 
            title="YouTube video player" 
            frameborder="0" 
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
            allowfullscreen>
          </iframe>
        </div>

      <!-- Main Page Content -->
      <div v-if="selectedPage.content" class="main-page-content" v-html="selectedPage.content"></div>

      <!-- Full Width Page Header Media Banner (Image or Video) -->
      <div v-if="pageHeaderMedia" class="hns-page-header-banner">
        <img 
          v-if="pageHeaderMedia.type === 'image'" 
          :src="pageHeaderMedia.url" 
          alt="Page Header" 
          class="hns-page-header-img" 
        />
        <div v-else-if="pageHeaderMedia.type === 'video'" class="hns-page-header-video-wrap">
          <iframe 
            :src="pageHeaderMedia.url" 
            title="Page Header Video" 
            frameborder="0" 
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
            allowfullscreen 
            class="hns-page-header-iframe"
          ></iframe>
        </div>
        <video 
          v-else-if="pageHeaderMedia.type === 'html5-video'" 
          :src="pageHeaderMedia.url" 
          controls 
          class="hns-page-header-video"
        ></video>
      </div>

      <!-- Main Content Layout with Sticky Left Sidebar & Right Sections Area -->
      <div class="hns-page-body-layout" :class="{ 'has-sidebar': navMenuItems.length > 0, 'sidebar-collapsed': isSidebarHidden }">
        <!-- Sticky Left Sidebar -->
        <aside v-if="navMenuItems.length > 0" class="hns-nav-sidebar" :class="{ 'is-collapsed': isSidebarHidden }" ref="sidebarNavRef">
          <div class="hns-sidebar-header">
            <div class="hns-sidebar-title-wrap">
              <svg class="hns-sidebar-icon" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="8" y1="6" x2="21" y2="6"></line>
                <line x1="8" y1="12" x2="21" y2="12"></line>
                <line x1="8" y1="18" x2="21" y2="18"></line>
                <line x1="3" y1="6" x2="3.01" y2="6"></line>
                <line x1="3" y1="12" x2="3.01" y2="12"></line>
                <line x1="3" y1="18" x2="3.01" y2="18"></line>
              </svg>
              <h3 class="hns-sidebar-title">Sections Index</h3>
            </div>
            <div class="hns-sidebar-actions">
              <button 
                type="button" 
                class="hns-sidebar-action-btn" 
                :title="isAllExpanded ? 'Collapse All' : 'Expand All'"
                @click="toggleExpandAll"
              >
                <svg v-if="isAllExpanded" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="4 14 12 6 20 14"></polyline>
                  <polyline points="4 18 12 10 20 18"></polyline>
                </svg>
                <svg v-else xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="4 6 12 14 20 6"></polyline>
                  <polyline points="4 10 12 18 20 10"></polyline>
                </svg>
              </button>
              <button 
                type="button" 
                class="hns-sidebar-action-btn hns-sidebar-hide-btn" 
                @click="handleHideSidebar"
                title="Hide Sidebar (<)"
              >
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="15 18 9 12 15 6"></polyline>
                </svg>
              </button>
              <button 
                type="button" 
                class="hns-sidebar-close-btn" 
                @click="isMobileDrawerOpen = false"
                title="Close Navigation"
              >
                âœ•
              </button>
            </div>
          </div>

          <!-- Quick Search Filter -->
          <div class="hns-sidebar-search-box" v-if="totalNavChildrenCount > 4">
            <svg class="hns-search-icon" xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="11" cy="11" r="8"></circle>
              <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
            </svg>
            <input 
              type="text" 
              v-model="navSearchQuery" 
              placeholder="Search sections..." 
              class="hns-sidebar-search-input"
            />
            <button v-if="navSearchQuery" type="button" @click="navSearchQuery = ''" class="hns-clear-search-btn">âœ•</button>
          </div>

          <!-- Scrollable Nav List -->
          <nav class="hns-sidebar-list" ref="sidebarListRef">
            <template v-for="parent in filteredNavMenuItems" :key="parent.id">
              <div class="hns-nav-parent-group" :class="{ 'is-collapsed': isGroupCollapsed(parent.id) }">
                <div 
                  class="hns-nav-parent-row"
                  :class="{ 
                    'is-active': activeNavId === parent.id || isParentActive(parent),
                    'is-scrolled-active': activeNavId === parent.id
                  }"
                  :data-nav-id="parent.id"
                  @click="handleParentRowClick(parent)"
                >
                  <div class="hns-nav-parent-clickable">
                    <span class="hns-nav-parent-num">{{ parent.num }}</span>
                    <span class="hns-nav-parent-title" :title="parent.title">{{ parent.title }}</span>
                  </div>

                  <button 
                    v-if="parent.children && parent.children.length > 0" 
                    type="button"
                    class="hns-nav-toggle-btn"
                    :title="isGroupCollapsed(parent.id) ? 'Expand' : 'Collapse'"
                    @click.stop="toggleGroupCollapse(parent.id)"
                  >
                    <svg 
                      class="hns-nav-chevron" 
                      :class="{ 'is-open': !isGroupCollapsed(parent.id) }"
                      xmlns="http://www.w3.org/2000/svg" 
                      width="13" 
                      height="13" 
                      viewBox="0 0 24 24" 
                      fill="none" 
                      stroke="currentColor" 
                      stroke-width="2.5" 
                      stroke-linecap="round" 
                      stroke-linejoin="round"
                    >
                      <polyline points="6 9 12 15 18 9"></polyline>
                    </svg>
                  </button>
                </div>

                <!-- Children (Subgroups / individual items) -->
                <div 
                  v-if="parent.children && parent.children.length > 0" 
                  v-show="!isGroupCollapsed(parent.id)"
                  class="hns-nav-children-list"
                >
                  <button
                    v-for="child in parent.children"
                    :key="child.id + '-' + child.num"
                    type="button"
                    class="hns-nav-child-btn"
                    :class="{ 'is-active': activeNavId === child.id }"
                    :data-nav-id="child.id"
                    @click="handleNavClick(child, parent)"
                    :title="child.title"
                  >
                    <span class="hns-nav-child-num">{{ child.num }}</span>
                    <span class="hns-nav-child-title">{{ child.title }}</span>
                  </button>
                </div>
              </div>
            </template>
            <div v-if="filteredNavMenuItems.length === 0" class="hns-sidebar-empty">
              No matching sections found
            </div>
          </nav>
        </aside>

        <!-- Right Side Sections Content Area -->
        <main class="hns-main-sections-area" style="display: flex; flex-direction: column;">
      <!-- Custom Sections Display -->
      <div v-if="Object.keys(groupedSections).length > 0" class="custom-sections-wrapper" :style="{ order: selectedPage.section_sort_order || 0 }">
        <template v-for="(groupSections, groupName) in groupedSections" :key="groupName">
          <!-- Main Title Box -->
          <h2 class="custom-section-title" :id="'sec-group-' + getSafeId(groupName)" v-if="groupName !== 'Default Group'" :style="{ backgroundColor: selectedPage?.group_title_color || '#1e3a8a' }">
            <span>{{ formatHeaderTitle(groupName, isFirstHeader('section', groupName)) }}</span>
            <HnsQrButton
              variant="banner"
              :groupName="groupName"
              :targetCode="'sec-group-' + getSafeId(groupName)"
              :pageName="props.pageName"
              :webCode="getActiveWebCode()"
              :portalTitle="selectedPage?.title || selectedPage?.name"
              :employeeName="employeeDisplayName"
            />
          </h2>
          
          <template v-for="(sec, idx) in groupSections" :key="'sec-'+idx">
            <div v-if="isDisplayed(sec)" class="custom-section" :id="'sec-item-' + getSecItemId(sec, idx)" :data-section-code="sec.section_code || ''">
            <!-- Sub Title Box -->
            <h3 class="custom-section-subtitle" v-if="sec.page_title" :style="{ backgroundColor: selectedPage?.sub_group_title_color || '#118ab2' }">
              <span>{{ formatHeaderTitle(sec.page_title, isFirstHeader('section_sub', sec.page_title || sec.name)) }}</span>
              <HnsQrButton
                variant="banner"
                :groupName="groupName"
                :tabName="sec.page_title"
                :targetCode="sec.section_code || sec.name"
                :pageName="props.pageName"
                :webCode="getActiveWebCode()"
                :portalTitle="selectedPage?.title || selectedPage?.name"
                :employeeName="employeeDisplayName"
              />
            </h3>

          <!-- Content Layout -->
          <div 
            class="custom-section-body" 
            :class="{ 
              'has-media': hasSectionMedia(sec), 
              'has-both-media': hasBothSectionMedia(sec), 
              'full-width': !hasSectionMedia(sec), 
              'media-only': hasSectionMedia(sec) && !hasAnySectionContent(sec), 
              'media-right': isMediaRight(sec) && !hasBothSectionMedia(sec) 
            }"
          >
            <!-- Media Container 1 (Left by default, or Right if media-right on single media) -->
            <div v-if="hasSectionMedia(sec)" class="custom-section-media">
              
              <!-- PDF -->
              <template v-if="getContainer1Type(sec) === 'pdf'">
                <div class="custom-pdf-container">
                  <a 
                    :href="getSectionPdfUrl(sec)" 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    class="custom-pdf-big-box"
                    title="Click to open PDF"
                    @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, sec.section_group || sec.page_title)"
                  >
                    <div class="pdf-big-icon-wrap">
                      <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                        <polyline points="14 2 14 8 20 8"></polyline>
                        <line x1="16" y1="13" x2="8" y2="13"></line>
                        <line x1="16" y1="17" x2="8" y2="17"></line>
                        <polyline points="10 9 9 9 8 9"></polyline>
                      </svg>
                      <span class="pdf-badge-tag">PDF</span>
                    </div>

                    <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>

                    <div class="pdf-big-btn">
                      <span>Click to view PDF</span>
                      <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <line x1="10" y1="14" x2="21" y2="3"></line>
                      </svg>
                    </div>
                  </a>
                </div>
              </template>

              <!-- Video -->
              <template v-else-if="getContainer1Type(sec) === 'video'">
                <video 
                  v-if="isDirectVideoFile(getSectionVideoSrc(sec))"
                  controls 
                  playsinline 
                  class="custom-media-video-player"
                  :src="getSectionVideoSrc(sec)"
                >
                  Your browser does not support the video tag.
                </video>
                <iframe 
                  v-else
                  :src="getEmbedUrl(getSectionVideoSrc(sec))" 
                  title="Video player" 
                  frameborder="0" 
                  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                  allowfullscreen
                ></iframe>
              </template>

              <!-- Image -->
              <template v-else-if="getContainer1Type(sec) === 'image'">
                <div class="custom-media-card">
                  <div class="media-preview-container">
                    <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                      <img 
                        v-if="!isImageFailed(getSectionImageSrc(sec))" 
                        :src="getSectionImageSrc(sec)" 
                        :alt="sec.page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(getSectionImageSrc(sec))"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                      </div>
                    </a>
                    <template v-else>
                      <img 
                        v-if="!isImageFailed(getSectionImageSrc(sec))" 
                        :src="getSectionImageSrc(sec)" 
                        :alt="sec.page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(getSectionImageSrc(sec))"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                      </div>
                    </template>
                  </div>
                  <div v-if="!isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                    <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                      <span>{{ sec.image_text }}</span>
                      <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                    </a>
                  </div>
                </div>
              </template>

            </div>
            
            <!-- Section Content Column -->
            <div 
              v-if="hasAnySectionContent(sec)" 
              class="custom-section-content"
            >
              <!-- Main Section Content (Light Gray Box) -->
              <div 
                v-if="hasSectionContent(sec.content)"
                class="content-box-current"
              >
                <HnsExpandableContent 
                  :content="sec.content"
                  :wordLimit="pageWordLimit"
                  :mobileFactor="pageMobileFactor"
                  :readMoreText="pageReadMoreText"
                />
              </div>

              <!-- Customer/Employee Custom Description for Section (1-2 Points Darker Gray Box) -->
              <div 
                v-if="hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)"
                class="content-box-customer"
              >
                <div class="customer-tab-description">
                    <HnsExpandableContent
                      :content="getCustomerItem(sec.section_code || sec.name || sec.page_title).description" 
                    :wordLimit="pageWordLimit" 
                    :mobileFactor="pageMobileFactor" 
                    :readMoreText="pageReadMoreText" 
                    customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(sec.section_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                          <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
              </div>
            </div>

            <!-- Media Container 2 (Right by default when BOTH exist) -->
            <div v-if="hasBothSectionMedia(sec)" class="custom-section-media video-media">
              
              <!-- PDF -->
              <template v-if="getContainer2Type(sec) === 'pdf'">
                <div class="custom-pdf-container">
                  <a 
                    :href="getSectionPdfUrl(sec)" 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    class="custom-pdf-big-box"
                    title="Click to open PDF"
                    @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, sec.section_group || sec.page_title)"
                  >
                    <div class="pdf-big-icon-wrap">
                      <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                        <polyline points="14 2 14 8 20 8"></polyline>
                        <line x1="16" y1="13" x2="8" y2="13"></line>
                        <line x1="16" y1="17" x2="8" y2="17"></line>
                        <polyline points="10 9 9 9 8 9"></polyline>
                      </svg>
                      <span class="pdf-badge-tag">PDF</span>
                    </div>

                    <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>

                    <div class="pdf-big-btn">
                      <span>Click to view PDF</span>
                      <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <line x1="10" y1="14" x2="21" y2="3"></line>
                      </svg>
                    </div>
                  </a>
                </div>
              </template>

              <!-- Video -->
              <template v-else-if="getContainer2Type(sec) === 'video'">
                <video 
                  v-if="isDirectVideoFile(getSectionVideoSrc(sec))"
                  controls 
                  playsinline 
                  class="custom-media-video-player"
                  :src="getSectionVideoSrc(sec)"
                >
                  Your browser does not support the video tag.
                </video>
                <iframe 
                  v-else
                  :src="getEmbedUrl(getSectionVideoSrc(sec))" 
                  title="Video player" 
                  frameborder="0" 
                  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                  allowfullscreen
                ></iframe>
              </template>

              <!-- Image -->
              <template v-else-if="getContainer2Type(sec) === 'image'">
                <div class="custom-media-card">
                  <div class="media-preview-container">
                    <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                      <img 
                        v-if="!isImageFailed(getSectionImageSrc(sec))" 
                        :src="getSectionImageSrc(sec)" 
                        :alt="sec.page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(getSectionImageSrc(sec))"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                      </div>
                    </a>
                    <template v-else>
                      <img 
                        v-if="!isImageFailed(getSectionImageSrc(sec))" 
                        :src="getSectionImageSrc(sec)" 
                        :alt="sec.page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(getSectionImageSrc(sec))"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                      </div>
                    </template>
                  </div>
                  <div v-if="!isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                    <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                      <span>{{ sec.image_text }}</span>
                      <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                    </a>
                  </div>
                </div>
              </template>

            </div>

          </div>



          <!-- Section Price Tag & Feedback (Bottom Right - Same as Tab) -->
          <div 
            v-if="(getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))) || isFeedbackAllowed || true"
            class="tab-price-bottom section-price-bottom"
          >
            <div class="price-badge" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))">
              <template v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate">
                <template v-if="hasSpecialDiscount(getPriceItem(sec.section_code || sec.name || sec.page_title))">
                  <span class="price-original">₹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                  <span class="price-special">₹{{ getFinalPrice(getPriceItem(sec.section_code || sec.name || sec.page_title)).toFixed(2) }}</span>
                  <span class="price-discount">({{ getDiscountPercentage(getPriceItem(sec.section_code || sec.name || sec.page_title)) }}% OFF)</span>
                </template>
                <template v-else>
                  <span class="price-selling">₹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                </template>
              </template>
              <div class="price-info-wrapper standalone-info" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)">
                
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
              </div>
              <div class="price-info-wrapper" v-else-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
              </div>
            </div>

            <!-- Feedback Pill Button -->
            <HnsFeedbackButton
              v-if="isFeedbackAllowed"
              :count="getSectionFeedbackCount(sec)"
              @click="handleFeedbackBtnClick($event, sec, { section: sec.page_title || sec.section_code || sec.name, tab: '', attachment: '' })"
            />
          </div>
          </div> <!-- closing custom-section -->
          </template>
        </template>
      </div>

      <!-- Grouped Tabs Display -->
      <div v-if="groupedTabs.length > 0" class="tabs-wrapper" :style="{ order: selectedPage.tab_sort_order || 0 }">
      <div v-for="(group, gIdx) in groupedTabs" :key="gIdx" class="tab-group-section" :id="'tab-group-' + getSafeId(group.name)">
        <h2 v-if="group.name && group.name !== 'Default Group'" class="custom-section-title" :style="{ backgroundColor: selectedPage?.group_title_color || '#1e3a8a' }">
          <span>{{ formatHeaderTitle(group.name, isFirstHeader('tab', group.name)) }}</span>
          <HnsQrButton
            variant="banner"
            :groupName="group.name"
            :targetCode="'tab-group-' + getSafeId(group.name)"
            :pageName="props.pageName"
            :webCode="getActiveWebCode()"
            :portalTitle="selectedPage?.title || selectedPage?.name"
            :employeeName="employeeDisplayName"
          />
        </h2>

        <!-- Matching Tab Section(s) -->
        <template v-for="(sec, sIdx) in getTabSections(group.name, group.rawName)" :key="'tab-sec-' + sIdx">
          <div v-if="isDisplayed(sec)" class="custom-section" :id="'sec-item-' + getSecItemId(sec, sIdx)" :data-section-code="sec.section_code || ''">
            <!-- Sub Title Box -->
            <h3 class="custom-section-subtitle" v-if="sec.page_title" :style="{ backgroundColor: selectedPage?.sub_group_title_color || '#118ab2' }">
              <span>{{ formatHeaderTitle(sec.page_title, isFirstHeader('section_sub', sec.page_title || sec.name)) }}</span>
              <HnsQrButton
                variant="banner"
                :groupName="group.name"
                :tabName="sec.page_title"
                :targetCode="sec.section_code || sec.name"
                :pageName="props.pageName"
                :webCode="getActiveWebCode()"
                :portalTitle="selectedPage?.title || selectedPage?.name"
                :employeeName="employeeDisplayName"
              />
            </h3>

            <!-- Content Layout -->
            <div 
              class="custom-section-body" 
              :class="{ 
                'has-media': hasSectionMedia(sec), 
                'has-both-media': hasBothSectionMedia(sec), 
                'full-width': !hasSectionMedia(sec), 
                'media-only': hasSectionMedia(sec) && !hasAnySectionContent(sec), 
                'media-right': isMediaRight(sec) && !hasBothSectionMedia(sec) 
              }"
            >
              <!-- Media Container 1 (Left by default, or Right if media-right on single media) -->
              <div v-if="hasSectionMedia(sec)" class="custom-section-media">
                
                <!-- PDF -->
                <template v-if="getContainer1Type(sec) === 'pdf'">
                  <div class="custom-pdf-container">
                    <a 
                      :href="getSectionPdfUrl(sec)" 
                      target="_blank" 
                      rel="noopener noreferrer" 
                      class="custom-pdf-big-box"
                      title="Click to open PDF"
                      @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, group.name, sec.page_title)"
                    >
                      <div class="pdf-big-icon-wrap">
                        <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                          <polyline points="14 2 14 8 20 8"></polyline>
                          <line x1="16" y1="13" x2="8" y2="13"></line>
                          <line x1="16" y1="17" x2="8" y2="17"></line>
                          <polyline points="10 9 9 9 8 9"></polyline>
                        </svg>
                        <span class="pdf-badge-tag">PDF</span>
                      </div>

                      <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>

                      <div class="pdf-big-btn">
                        <span>Click to view PDF</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                          <polyline points="15 3 21 3 21 9"></polyline>
                          <line x1="10" y1="14" x2="21" y2="3"></line>
                        </svg>
                      </div>
                    </a>
                  </div>
                </template>

                <!-- Video -->
                <template v-else-if="getContainer1Type(sec) === 'video'">
                  <video 
                    v-if="isDirectVideoFile(getSectionVideoSrc(sec))"
                    controls 
                    playsinline 
                    class="custom-media-video-player"
                    :src="getSectionVideoSrc(sec)"
                  >
                    Your browser does not support the video tag.
                  </video>
                  <iframe 
                    v-else
                    :src="getEmbedUrl(getSectionVideoSrc(sec))" 
                    title="Video player" 
                    frameborder="0" 
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                    allowfullscreen
                  ></iframe>
                </template>

                <!-- Image -->
                <template v-else-if="getContainer1Type(sec) === 'image'">
                  <div class="custom-media-card">
                    <div class="media-preview-container">
                      <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                        <img 
                          v-if="!isImageFailed(getSectionImageSrc(sec))" 
                          :src="getSectionImageSrc(sec)" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(getSectionImageSrc(sec))"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </a>
                      <template v-else>
                        <img 
                          v-if="!isImageFailed(getSectionImageSrc(sec))" 
                          :src="getSectionImageSrc(sec)" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(getSectionImageSrc(sec))"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </template>
                    </div>
                    <div v-if="!isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                      <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                        <span>{{ sec.image_text }}</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                      </a>
                    </div>
                  </div>
                </template>

              </div>
              
              <!-- Section Content Column -->
              <div 
                v-if="hasAnySectionContent(sec)" 
                class="custom-section-content"
              >
                <!-- Main Section Content (Light Gray Box) -->
                <div 
                  v-if="hasSectionContent(sec.content)"
                  class="content-box-current"
                >
                  <HnsExpandableContent 
                    :content="sec.content"
                    :wordLimit="pageWordLimit"
                    :mobileFactor="pageMobileFactor"
                    :readMoreText="pageReadMoreText"
                  />
                </div>

                <!-- Customer/Employee Custom Description for Section (1-2 Points Darker Gray Box) -->
                <div 
                  v-if="hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)"
                  class="content-box-customer"
                >
                  <div class="customer-tab-description">
                      <HnsExpandableContent 
                        :content="getCustomerItem(sec.section_code || sec.name || sec.page_title).description" 
                        :wordLimit="pageWordLimit" 
                        :mobileFactor="pageMobileFactor" 
                        :readMoreText="pageReadMoreText" 
                        customClass="customer-desc-html"
                      >
                        <template #note v-if="getPriceItem(sec.section_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title)?.selling_rate">
                          <div class="price-info-wrapper standalone-info">
                            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                            <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                          </div>
                        </template>
                      </HnsExpandableContent>
                    </div>
                </div>
              </div>

              <!-- Media Container 2 (Right by default when BOTH exist) -->
              <div v-if="hasBothSectionMedia(sec)" class="custom-section-media video-media">
                
                <!-- PDF -->
                <template v-if="getContainer2Type(sec) === 'pdf'">
                  <div class="custom-pdf-container">
                    <a 
                      :href="getSectionPdfUrl(sec)" 
                      target="_blank" 
                      rel="noopener noreferrer" 
                      class="custom-pdf-big-box"
                      title="Click to open PDF"
                      @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, group.name, sec.page_title)"
                    >
                      <div class="pdf-big-icon-wrap">
                        <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                          <polyline points="14 2 14 8 20 8"></polyline>
                          <line x1="16" y1="13" x2="8" y2="13"></line>
                          <line x1="16" y1="17" x2="8" y2="17"></line>
                          <polyline points="10 9 9 9 8 9"></polyline>
                        </svg>
                        <span class="pdf-badge-tag">PDF</span>
                      </div>

                      <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>

                      <div class="pdf-big-btn">
                        <span>Click to view PDF</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                          <polyline points="15 3 21 3 21 9"></polyline>
                          <line x1="10" y1="14" x2="21" y2="3"></line>
                        </svg>
                      </div>
                    </a>
                  </div>
                </template>

                <!-- Video -->
                <template v-else-if="getContainer2Type(sec) === 'video'">
                  <video 
                    v-if="isDirectVideoFile(getSectionVideoSrc(sec))"
                    controls 
                    playsinline 
                    class="custom-media-video-player"
                    :src="getSectionVideoSrc(sec)"
                  >
                    Your browser does not support the video tag.
                  </video>
                  <iframe 
                    v-else
                    :src="getEmbedUrl(getSectionVideoSrc(sec))" 
                    title="Video player" 
                    frameborder="0" 
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                    allowfullscreen
                  ></iframe>
                </template>

                <!-- Image -->
                <template v-else-if="getContainer2Type(sec) === 'image'">
                  <div class="custom-media-card">
                    <div class="media-preview-container">
                      <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                        <img 
                          v-if="!isImageFailed(getSectionImageSrc(sec))" 
                          :src="getSectionImageSrc(sec)" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(getSectionImageSrc(sec))"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </a>
                      <template v-else>
                        <img 
                          v-if="!isImageFailed(getSectionImageSrc(sec))" 
                          :src="getSectionImageSrc(sec)" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(getSectionImageSrc(sec))"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </template>
                    </div>
                    <div v-if="!isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                      <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                        <span>{{ sec.image_text }}</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                      </a>
                    </div>
                  </div>
                </template>

              </div>

            </div>

            <!-- Section Price Tag & Feedback (Bottom Right - Same as Tab) -->
            <div 
              v-if="(getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))) || isFeedbackAllowed || true"
              class="tab-price-bottom section-price-bottom"
            >
              <div class="price-badge" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))">
                <template v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate">
                  <template v-if="hasSpecialDiscount(getPriceItem(sec.section_code || sec.name || sec.page_title))">
                    <span class="price-original">₹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                    <span class="price-special">₹{{ getFinalPrice(getPriceItem(sec.section_code || sec.name || sec.page_title)).toFixed(2) }}</span>
                    <span class="price-discount">({{ getDiscountPercentage(getPriceItem(sec.section_code || sec.name || sec.page_title)) }}% OFF)</span>
                  </template>
                  <template v-else>
                    <span class="price-selling">₹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                  </template>
                </template>
                <div class="price-info-wrapper standalone-info" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                  <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                </div>
                <div class="price-info-wrapper" v-else-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description">
                  <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                  <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                </div>
              </div>

              <!-- Feedback Pill Button -->
              <HnsFeedbackButton
                v-if="isFeedbackAllowed"
                :count="getSectionFeedbackCount(sec)"
                @click="handleFeedbackBtnClick($event, sec, { section: sec.page_title || sec.section_code || sec.name, tab: '', attachment: '' })"
              />
            </div>
          </div>
        </template>

        <!-- Horizontal Tabs Group -->
        <div v-if="group.horizontal.length > 0" class="horizontal-group">
          <!-- Desktop Tabs View -->
          <div class="desktop-tabs">
            <nav
              class="sections-navbar"
              :class="{ 'is-scrollable': shouldShowHorizontalTabScroll(group) }"
              :style="getHorizontalTabListStyle(group)"
              :ref="(el) => setHorizontalTabListRef(group.name, el)"
            >
              <button 
                v-for="(sec, idx) in group.horizontal" 
                :key="idx"
                :class="['section-nav-link', { active: (activeHorizontalIndices[group.name] ?? 0) === idx }]"
                :data-tab-code="sec.tab_code || ''"
                @click="selectTab('horizontal', group.name, idx)"
              >
                <span>{{ sec.page_title }}</span>
              </button>
            </nav>
            <div class="horizontal-viewport" v-if="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]">
              <div class="tab-layout" :class="{ 'has-media': group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image || getEmbedUrl(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].video_url) }">
                <!-- Tab Media -->
                <div v-if="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image || getEmbedUrl(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].video_url)" class="tab-media-wrapper">
                  <template v-if="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image">
                    <a v-if="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_click_url" :href="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                      <img 
                        v-if="!isImageFailed(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image)" 
                        :src="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image" 
                        :alt="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image)"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title || 'Image' }}</span>
                      </div>
                    </a>
                    <template v-else>
                      <img 
                        v-if="!isImageFailed(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image)" 
                        :src="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image" 
                        :alt="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title || 'Image'" 
                        class="custom-media-img"
                        @error="handleImageError(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image)"
                      />
                      <div v-else class="media-placeholder-box">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title || 'Image' }}</span>
                      </div>
                    </template>
                    <div v-if="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image && !isImageFailed(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image) && group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_click_url && group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_text" class="image-text-link-wrapper">
                      <a :href="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                        <span>{{ group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].image_text }}</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                      </a>
                    </div>
                  </template>
                  <iframe v-else-if="getEmbedUrl(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].video_url)" 
                    :src="getEmbedUrl(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].video_url)" 
                    title="YouTube video player" 
                    frameborder="0" 
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                    allowfullscreen>
                  </iframe>
                </div>
                <!-- Tab Content Container -->
                <div 
                  v-if="hasAnyTabContent(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0])"
                  class="tab-content-container"
                >
                  <!-- Tab Main Content (Light Gray Box) -->
                  <div 
                    v-if="hasSectionContent(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].content)"
                    class="content-box-current"
                  >
                    <HnsExpandableContent 
                      :content="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].content"
                      :wordLimit="pageWordLimit"
                      :mobileFactor="pageMobileFactor"
                      :readMoreText="pageReadMoreText"
                      customClass="section-html-content"
                    />
                  </div>

                  <!-- Customer Details & Description (1-2 Points Darker Gray Box) -->
                  <div 
                    v-if="hasSectionContent(getCustomerItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.description)"
                    class="content-box-customer"
                  >
                    <div class="customer-tab-description">
                    <HnsExpandableContent
                      :content="getCustomerItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).description"
                        :wordLimit="pageWordLimit"
                        :mobileFactor="pageMobileFactor"
                        :readMoreText="pageReadMoreText"
                        customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.short_description && !getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                          <div class="price-info-tooltip" v-html="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
                  </div>

                  <HnsTabAnswerBox
                    v-if="hasTabAnswerOrExplanation(getActiveHorizontalTab(group))"
                    :answer="getVisibleTabAnswer(getActiveHorizontalTab(group))"
                    :explanation="getVisibleTabExplanation(getActiveHorizontalTab(group))"
                  />
                </div>
              </div>

              <!-- Price Tag & Feedback (Bottom Right) -->
              <div 
                v-if="(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title) && (getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate || (getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description && !hasSectionContent(getCustomerItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.description)))) || isFeedbackAllowed || true"
                class="tab-price-bottom"
              >
                <div class="price-badge" v-if="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title) && (getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate || (getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description && !hasSectionContent(getCustomerItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.description)))">
                  <template v-if="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate">
                    <template v-if="hasSpecialDiscount(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title))">
                      <span class="price-original">â‚¹{{ Number(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate).toFixed(2) }}</span>
                      <span class="price-special">â‚¹{{ getFinalPrice(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)).toFixed(2) }}</span>
                      <span class="price-discount">({{ getDiscountPercentage(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)) }}% OFF)</span>
                    </template>
                    <template v-else>
                      <span class="price-selling">â‚¹{{ Number(getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate).toFixed(2) }}</span>
                    </template>
                  </template>
                  <div class="price-info-wrapper standalone-info" v-if="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description && !getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).selling_rate && !hasSectionContent(getCustomerItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title)?.description)">
                    
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                    <div class="price-info-tooltip" v-html="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description"></div>
                  </div>
                  <div class="price-info-wrapper" v-else-if="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description">
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                    <div class="price-info-tooltip" v-html="getPriceItem(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].name || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0].page_title).short_description"></div>
                  </div>
                </div>

                <!-- Feedback Pill Button -->
                <HnsQrButton
                  :groupName="group.name"
                  :tabName="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.page_title"
                  :targetCode="group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.name"
                  :pageName="props.pageName"
                  :webCode="getActiveWebCode()"
                  :portalTitle="selectedPage?.title || selectedPage?.name"
                  :employeeName="employeeDisplayName"
                />
                <HnsFeedbackButton
                  v-if="isFeedbackAllowed"
                  :count="getSectionFeedbackCount(group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0])"
                  @click="handleFeedbackBtnClick($event, group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0], { section: (group.name && group.name !== 'Default Group') ? group.name : '', tab: group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.page_title || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.tab_code || group.horizontal[activeHorizontalIndices[group.name] >= 0 ? activeHorizontalIndices[group.name] : 0]?.name || '', attachment: '' })"
                />
              </div>
            </div>
          </div>

          <!-- Mobile Accordion View -->
          <div class="mobile-accordion">
            <div class="mobile-accordion-group">
              <div 
                v-for="(sec, idx) in group.horizontal" 
                :key="'m-h-' + idx"
                class="mobile-accordion-item"
                :class="{ 'is-active': isHorizontalTabActive(group.name, idx) }"
              >
                <button 
                  type="button" 
                  class="mobile-accordion-header"
                  :class="{ 'is-active': isHorizontalTabActive(group.name, idx) }"
                  :data-tab-code="sec.tab_code || ''"
                  @click="toggleHorizontalTab(group.name, idx)"
                >
                  <div class="mobile-accordion-title-wrap">
                    <span>{{ sec.page_title }}</span>
                  </div>
                  <svg 
                    class="mobile-accordion-chevron" 
                    :class="{ 'is-open': isHorizontalTabActive(group.name, idx) }"
                    xmlns="http://www.w3.org/2000/svg" 
                    width="18" 
                    height="18" 
                    viewBox="0 0 24 24" 
                    fill="none" 
                    stroke="currentColor" 
                    stroke-width="2.5" 
                    stroke-linecap="round" 
                    stroke-linejoin="round"
                  >
                    <polyline points="6 9 12 15 18 9"></polyline>
                  </svg>
                </button>

                <!-- Accordion Content Below Clicked Tab -->
                <div v-show="isHorizontalTabActive(group.name, idx)" class="mobile-accordion-body">
                  <!-- Tab Media -->
                  <div v-if="sec.image || getEmbedUrl(sec.video_url)" class="tab-media-wrapper">
                    <template v-if="sec.image">
                      <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                        <img 
                          v-if="!isImageFailed(sec.image)" 
                          :src="sec.image" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(sec.image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </a>
                      <template v-else>
                        <img 
                          v-if="!isImageFailed(sec.image)" 
                          :src="sec.image" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(sec.image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </template>
                      <div v-if="sec.image && !isImageFailed(sec.image) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                        <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                          <span>{{ sec.image_text }}</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                        </a>
                      </div>
                    </template>
                    <iframe v-else-if="getEmbedUrl(sec.video_url)" 
                      :src="getEmbedUrl(sec.video_url)" 
                      title="YouTube video player" 
                      frameborder="0" 
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                      allowfullscreen>
                    </iframe>
                  </div>

                  <!-- Tab Content Container -->
                  <div 
                    v-if="hasAnyTabContent(sec)"
                    class="tab-content-container"
                  >
                    <div 
                      v-if="hasSectionContent(sec.content)"
                      class="content-box-current"
                    >
                      <HnsExpandableContent 
                        :content="sec.content"
                        :wordLimit="pageWordLimit"
                        :mobileFactor="pageMobileFactor"
                        :readMoreText="pageReadMoreText"
                        customClass="section-html-content"
                      />
                    </div>

                    <!-- Customer Details & Description -->
                    <div 
                      v-if="hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)"
                      class="content-box-customer"
                    >
                      <div class="customer-tab-description">
                    <HnsExpandableContent
                      :content="getCustomerItem(sec.tab_code || sec.name || sec.page_title).description" 
                          :wordLimit="pageWordLimit" 
                          :mobileFactor="pageMobileFactor" 
                          :readMoreText="pageReadMoreText" 
                          customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.tab_code || sec.name || sec.page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                          <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
                    </div>

                    <HnsTabAnswerBox
                      v-if="hasTabAnswerOrExplanation(sec)"
                      :answer="getVisibleTabAnswer(sec)"
                      :explanation="getVisibleTabExplanation(sec)"
                    />
                  </div>

                  <!-- Price Tag & Feedback -->
                  <div 
                    v-if="(getPriceItem(sec.tab_code || sec.name || sec.page_title) && (getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)))) || isFeedbackAllowed || true"
                    class="tab-price-bottom"
                  >
                    <div class="price-badge" v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title) && (getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)))">
                      <template v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate">
                        <template v-if="hasSpecialDiscount(getPriceItem(sec.tab_code || sec.name || sec.page_title))">
                          <span class="price-original">₹{{ Number(getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                          <span class="price-special">₹{{ getFinalPrice(getPriceItem(sec.tab_code || sec.name || sec.page_title)).toFixed(2) }}</span>
                          <span class="price-discount">({{ getDiscountPercentage(getPriceItem(sec.tab_code || sec.name || sec.page_title)) }}% OFF)</span>
                        </template>
                        <template v-else>
                          <span class="price-selling">₹{{ Number(getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                        </template>
                      </template>
                      <div class="price-info-wrapper standalone-info" v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)">
                        
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                        <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                      </div>
                      <div class="price-info-wrapper" v-else-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description">
                        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                        <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                      </div>
                    </div>

                    <HnsQrButton
                      :groupName="group.name"
                      :tabName="sec.page_title"
                      :targetCode="sec.tab_code || sec.name"
                      :pageName="props.pageName"
                      :webCode="getActiveWebCode()"
                      :portalTitle="selectedPage?.title || selectedPage?.name"
                      :employeeName="employeeDisplayName"
                    />
                    <HnsFeedbackButton
                      v-if="isFeedbackAllowed"
                      :count="getSectionFeedbackCount(sec)"
                      @click="handleFeedbackBtnClick($event, sec, { section: (group.name && group.name !== 'Default Group') ? group.name : '', tab: sec.page_title || sec.tab_code || sec.name || '', attachment: '' })"
                    />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Vertical Tabs Group -->
        <div v-if="group.vertical.length > 0" class="vertical-group">
          <!-- Desktop Vertical Tabs View -->
          <div class="desktop-tabs">
            <div class="viewport-wrapper">
              <aside class="vertical-sidebar" :class="{ 'is-scrollable': shouldShowVerticalTabScroll(group) }">
                <div
                  class="sidebar-links"
                  :class="{ 'is-scrollable': shouldShowVerticalTabScroll(group) }"
                  :style="getVerticalTabListStyle(group)"
                  :ref="(el) => setVerticalTabListRef(group.name, el)"
                >
                  <button 
                    v-for="(sec, idx) in group.vertical" 
                    :key="idx"
                    :class="['sidebar-nav-link', { active: (activeVerticalIndices[group.name] ?? 0) === idx }]"
                    :data-tab-code="sec.tab_code || ''"
                    @click="selectTab('vertical', group.name, idx)"
                  >
                    <svg class="tab-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                    <span style="flex: 1;">{{ sec.page_title }}</span>
                  </button>
                </div>
              </aside>

              <!-- Dynamic Content -->
              <div class="section-viewport" v-if="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]">
                <div class="tab-layout" :class="{ 'has-media': group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image || getEmbedUrl(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].video_url) }">
                  <!-- Tab Media -->
                  <div v-if="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image || getEmbedUrl(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].video_url)" class="tab-media-wrapper">
                    <template v-if="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image">
                      <a v-if="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_click_url" :href="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                        <img 
                          v-if="!isImageFailed(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image)" 
                          :src="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image" 
                          :alt="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title || 'Image' }}</span>
                        </div>
                      </a>
                      <template v-else>
                        <img 
                          v-if="!isImageFailed(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image)" 
                          :src="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image" 
                          :alt="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title || 'Image' }}</span>
                        </div>
                      </template>
                      <div v-if="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image && !isImageFailed(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image) && group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_click_url && group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_text" class="image-text-link-wrapper">
                        <a :href="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                          <span>{{ group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].image_text }}</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                        </a>
                      </div>
                    </template>
                    <iframe v-else-if="getEmbedUrl(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].video_url)" 
                      :src="getEmbedUrl(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].video_url)" 
                      title="YouTube video player" 
                      frameborder="0" 
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                      allowfullscreen>
                    </iframe>
                  </div>
                  <!-- Tab Content Container -->
                  <div 
                    v-if="hasAnyTabContent(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0])"
                    class="tab-content-container"
                  >
                    <!-- Tab Main Content (Light Gray Box) -->
                    <div 
                      v-if="hasSectionContent(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].content)"
                      class="content-box-current"
                    >
                      <HnsExpandableContent 
                        :content="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].content"
                        :wordLimit="pageWordLimit"
                        :mobileFactor="pageMobileFactor"
                        :readMoreText="pageReadMoreText"
                        customClass="section-html-content"
                      />
                    </div>

                    <!-- Customer Details & Description (1-2 Points Darker Gray Box) -->
                    <div 
                      v-if="hasSectionContent(getCustomerItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.description)"
                      class="content-box-customer"
                    >
                      <div class="customer-tab-description">
                    <HnsExpandableContent
                      :content="getCustomerItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).description"
                          :wordLimit="pageWordLimit"
                          :mobileFactor="pageMobileFactor"
                          :readMoreText="pageReadMoreText"
                          customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.short_description && !getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                          <div class="price-info-tooltip" v-html="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
                    </div>

                    <HnsTabAnswerBox
                      v-if="hasTabAnswerOrExplanation(getActiveVerticalTab(group))"
                      :answer="getVisibleTabAnswer(getActiveVerticalTab(group))"
                      :explanation="getVisibleTabExplanation(getActiveVerticalTab(group))"
                    />
                  </div>
                </div>

                <!-- Price Tag & Feedback (Bottom Right) -->
                <div 
                  v-if="(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title) && (getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate || (getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description && !hasSectionContent(getCustomerItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.description)))) || isFeedbackAllowed || true"
                  class="tab-price-bottom"
                >
                  <div class="price-badge" v-if="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title) && (getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate || (getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description && !hasSectionContent(getCustomerItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.description)))">
                    <template v-if="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate">
                      <template v-if="hasSpecialDiscount(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title))">
                        <span class="price-original">₹{{ Number(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate).toFixed(2) }}</span>
                        <span class="price-special">₹{{ getFinalPrice(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)).toFixed(2) }}</span>
                        <span class="price-discount">({{ getDiscountPercentage(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)) }}% OFF)</span>
                      </template>
                      <template v-else>
                        <span class="price-selling">₹{{ Number(getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate).toFixed(2) }}</span>
                      </template>
                    </template>
                    <div class="price-info-wrapper standalone-info" v-if="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description && !getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).selling_rate && !hasSectionContent(getCustomerItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title)?.description)">
                      
                      <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                      <div class="price-info-tooltip" v-html="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description"></div>
                    </div>
                    <div class="price-info-wrapper" v-else-if="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description">
                      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                      <div class="price-info-tooltip" v-html="getPriceItem(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].name || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0].page_title).short_description"></div>
                    </div>
                  </div>

                  <!-- Feedback Pill Button -->
                  <HnsQrButton
                    :groupName="group.name"
                    :tabName="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.page_title"
                    :targetCode="group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.name"
                    :pageName="props.pageName"
                    :webCode="getActiveWebCode()"
                    :portalTitle="selectedPage?.title || selectedPage?.name"
                    :employeeName="employeeDisplayName"
                  />
                  <HnsFeedbackButton
                    v-if="isFeedbackAllowed"
                    :count="getSectionFeedbackCount(group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0])"
                    @click="handleFeedbackBtnClick($event, group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0], { section: (group.name && group.name !== 'Default Group') ? group.name : '', tab: group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.page_title || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.tab_code || group.vertical[activeVerticalIndices[group.name] >= 0 ? activeVerticalIndices[group.name] : 0]?.name || '', attachment: '' })"
                  />
                </div>
              </div>
            </div>
          </div>

          <!-- Mobile Accordion View -->
          <div class="mobile-accordion">
            <div class="mobile-accordion-group">
              <div 
                v-for="(sec, idx) in group.vertical" 
                :key="'m-v-' + idx"
                class="mobile-accordion-item"
                :class="{ 'is-active': isVerticalTabActive(group.name, idx) }"
              >
                <button 
                  type="button" 
                  class="mobile-accordion-header"
                  :class="{ 'is-active': isVerticalTabActive(group.name, idx) }"
                  @click="toggleVerticalTab(group.name, idx)"
                >
                  <div class="mobile-accordion-title-wrap">
                    <svg class="tab-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                    <span>{{ sec.page_title }}</span>
                  </div>
                  <svg 
                    class="mobile-accordion-chevron" 
                    :class="{ 'is-open': isVerticalTabActive(group.name, idx) }"
                    xmlns="http://www.w3.org/2000/svg" 
                    width="18" 
                    height="18" 
                    viewBox="0 0 24 24" 
                    fill="none" 
                    stroke="currentColor" 
                    stroke-width="2.5" 
                    stroke-linecap="round" 
                    stroke-linejoin="round"
                  >
                    <polyline points="6 9 12 15 18 9"></polyline>
                  </svg>
                </button>

                <!-- Accordion Content Below Clicked Tab -->
                <div v-show="isVerticalTabActive(group.name, idx)" class="mobile-accordion-body">
                  <!-- Tab Media -->
                  <div v-if="sec.image || getEmbedUrl(sec.video_url)" class="tab-media-wrapper">
                    <template v-if="sec.image">
                      <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay">
                        <img 
                          v-if="!isImageFailed(sec.image)" 
                          :src="sec.image" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(sec.image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </a>
                      <template v-else>
                        <img 
                          v-if="!isImageFailed(sec.image)" 
                          :src="sec.image" 
                          :alt="sec.page_title || 'Image'" 
                          class="custom-media-img"
                          @error="handleImageError(sec.image)"
                        />
                        <div v-else class="media-placeholder-box">
                          <div class="placeholder-icon-wrap">
                            <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                              <circle cx="8.5" cy="8.5" r="1.5"></circle>
                              <polyline points="21 15 16 10 5 21"></polyline>
                            </svg>
                          </div>
                          <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                        </div>
                      </template>
                      <div v-if="sec.image && !isImageFailed(sec.image) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                        <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link">
                          <span>{{ sec.image_text }}</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                        </a>
                      </div>
                    </template>
                    <iframe v-else-if="getEmbedUrl(sec.video_url)" 
                      :src="getEmbedUrl(sec.video_url)" 
                      title="YouTube video player" 
                      frameborder="0" 
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                      allowfullscreen>
                    </iframe>
                  </div>

                  <!-- Tab Content Container -->
                  <div 
                    v-if="hasAnyTabContent(sec)"
                    class="tab-content-container"
                  >
                    <div 
                      v-if="hasSectionContent(sec.content)"
                      class="content-box-current"
                    >
                      <HnsExpandableContent 
                        :content="sec.content"
                        :wordLimit="pageWordLimit"
                        :mobileFactor="pageMobileFactor"
                        :readMoreText="pageReadMoreText"
                        customClass="section-html-content"
                      />
                    </div>

                    <!-- Customer Details & Description -->
                    <div 
                      v-if="hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)"
                      class="content-box-customer"
                    >
                      <div class="customer-tab-description">
                    <HnsExpandableContent
                      :content="getCustomerItem(sec.tab_code || sec.name || sec.page_title).description" 
                          :wordLimit="pageWordLimit" 
                          :mobileFactor="pageMobileFactor" 
                          :readMoreText="pageReadMoreText" 
                          customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.tab_code || sec.name || sec.page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                          <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
                    </div>

                    <HnsTabAnswerBox
                      v-if="hasTabAnswerOrExplanation(sec)"
                      :answer="getVisibleTabAnswer(sec)"
                      :explanation="getVisibleTabExplanation(sec)"
                    />
                  </div>

                  <!-- Price Tag & Feedback -->
                  <div 
                    v-if="(getPriceItem(sec.tab_code || sec.name || sec.page_title) && (getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)))) || isFeedbackAllowed || true"
                    class="tab-price-bottom"
                  >
                    <div class="price-badge" v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title) && (getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)))">
                      <template v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate">
                        <template v-if="hasSpecialDiscount(getPriceItem(sec.tab_code || sec.name || sec.page_title))">
                          <span class="price-original">₹{{ Number(getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                          <span class="price-special">₹{{ getFinalPrice(getPriceItem(sec.tab_code || sec.name || sec.page_title)).toFixed(2) }}</span>
                          <span class="price-discount">({{ getDiscountPercentage(getPriceItem(sec.tab_code || sec.name || sec.page_title)) }}% OFF)</span>
                        </template>
                        <template v-else>
                          <span class="price-selling">₹{{ Number(getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                        </template>
                      </template>
                      <div class="price-info-wrapper standalone-info" v-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description && !getPriceItem(sec.tab_code || sec.name || sec.page_title).selling_rate && !hasSectionContent(getCustomerItem(sec.tab_code || sec.name || sec.page_title)?.description)">
                        
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                        <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                      </div>
                      <div class="price-info-wrapper" v-else-if="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description">
                        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                        <div class="price-info-tooltip" v-html="getPriceItem(sec.tab_code || sec.name || sec.page_title).short_description"></div>
                      </div>
                    </div>

                    <HnsQrButton
                      :groupName="group.name"
                      :tabName="sec.page_title"
                      :targetCode="sec.tab_code || sec.name"
                      :pageName="props.pageName"
                      :webCode="getActiveWebCode()"
                      :portalTitle="selectedPage?.title || selectedPage?.name"
                      :employeeName="employeeDisplayName"
                    />
                    <HnsFeedbackButton
                      v-if="isFeedbackAllowed"
                      :count="getSectionFeedbackCount(sec)"
                      @click="handleFeedbackBtnClick($event, sec, { section: (group.name && group.name !== 'Default Group') ? group.name : '', tab: sec.page_title || sec.tab_code || sec.name || '', attachment: '' })"
                    />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      </div>
      
      <!-- Grouped Attachments (Dynamic) -->
      <div v-if="Object.keys(groupedAttachments).length > 0" class="attachments-wrapper" :style="{ order: selectedPage.attachment_sort_order || 0 }">
      <template v-if="Object.keys(groupedAttachments).length > 0">
        <div class="attachment-section-container" v-for="(groupData, groupTitle) in groupedAttachments" :key="groupTitle" :id="'att-group-' + getSafeId(groupTitle)">
          <!-- Main Title Banner -->
          <h2 class="custom-section-title" v-if="groupTitle !== 'Attachments' && groupTitle !== 'General'" :style="{ backgroundColor: selectedPage?.group_title_color || '#1e3a8a' }">
            <span>{{ formatHeaderTitle(groupTitle, isFirstHeader('attachment', groupTitle)) }}</span>
            <HnsQrButton
              variant="banner"
              :groupName="groupTitle"
              :targetCode="'att-group-' + getSafeId(groupTitle)"
              :pageName="props.pageName"
              :webCode="getActiveWebCode()"
              :portalTitle="selectedPage?.title || selectedPage?.name"
              :employeeName="employeeDisplayName"
            />
          </h2>

          <!-- Matching Attachment Section(s) -->
          <template v-for="(sec, sIdx) in getAttachmentSections(groupTitle)" :key="'att-sec-' + sIdx">
            <div v-if="isDisplayed(sec)" class="custom-section" :id="'sec-item-' + getSecItemId(sec, sIdx)" :data-section-code="sec.section_code || ''">
              <!-- Sub Title Box -->
              <h3 class="custom-section-subtitle" v-if="sec.page_title" :style="{ backgroundColor: selectedPage?.sub_group_title_color || '#118ab2' }">
                <span>{{ formatHeaderTitle(sec.page_title, isFirstHeader('section_sub', sec.page_title || sec.name)) }}</span>
                <HnsQrButton
                  variant="banner"
                  :groupName="groupTitle"
                  :tabName="sec.page_title"
                  :targetCode="sec.section_code || sec.name"
                  :pageName="props.pageName"
                  :webCode="getActiveWebCode()"
                  :portalTitle="selectedPage?.title || selectedPage?.name"
                  :employeeName="employeeDisplayName"
                />
              </h3>

              <!-- Content Layout -->
              <div 
                class="custom-section-body" 
                :class="{ 
                  'has-media': hasSectionMedia(sec), 
                  'has-both-media': hasBothSectionMedia(sec), 
                  'full-width': !hasSectionMedia(sec), 
                  'media-only': hasSectionMedia(sec) && !hasAnySectionContent(sec), 
                  'media-right': isMediaRight(sec) && !hasBothSectionMedia(sec) 
                }"
              >
                <!-- Media Container 1 -->
                <div v-if="hasSectionMedia(sec)" class="custom-section-media">
                  <template v-if="getContainer1Type(sec) === 'pdf'">
                    <div class="custom-pdf-container">
                      <a :href="getSectionPdfUrl(sec)" target="_blank" rel="noopener noreferrer" class="custom-pdf-big-box" title="Click to open PDF" @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, groupTitle)">
                        <div class="pdf-big-icon-wrap">
                          <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                            <polyline points="14 2 14 8 20 8"></polyline>
                            <line x1="16" y1="13" x2="8" y2="13"></line>
                            <line x1="16" y1="17" x2="8" y2="17"></line>
                            <polyline points="10 9 9 9 8 9"></polyline>
                          </svg>
                          <span class="pdf-badge-tag">PDF</span>
                        </div>
                        <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>
                        <div class="pdf-big-btn">
                          <span>Click to view PDF</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                            <polyline points="15 3 21 3 21 9"></polyline>
                            <line x1="10" y1="14" x2="21" y2="3"></line>
                          </svg>
                        </div>
                      </a>
                    </div>
                  </template>
                  <template v-else-if="getContainer1Type(sec) === 'video'">
                    <video v-if="isDirectVideoFile(getSectionVideoSrc(sec))" controls playsinline class="custom-media-video-player" :src="getSectionVideoSrc(sec)">Your browser does not support the video tag.</video>
                    <iframe v-else :src="getEmbedUrl(getSectionVideoSrc(sec))" title="Video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
                  </template>
                  <template v-else-if="getContainer1Type(sec) === 'image'">
                    <div class="custom-media-card">
                      <div class="media-preview-container">
                        <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay" @click="logAttachmentClickActivity({ attachment: getSectionImageSrc(sec), image_click_url: sec.image_click_url, drive_label: sec.page_title, name: sec.page_title }, groupTitle)">
                          <img v-if="!isImageFailed(getSectionImageSrc(sec))" :src="getSectionImageSrc(sec)" :alt="sec.page_title || 'Image'" class="custom-media-img" @error="handleImageError(getSectionImageSrc(sec))" />
                          <div v-else class="media-placeholder-box">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><polyline points="21 15 16 10 5 21"></polyline></svg>
                            </div>
                            <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                          </div>
                        </a>
                        <template v-else>
                          <img v-if="!isImageFailed(getSectionImageSrc(sec))" :src="getSectionImageSrc(sec)" :alt="sec.page_title || 'Image'" class="custom-media-img" @error="handleImageError(getSectionImageSrc(sec))" />
                          <div v-else class="media-placeholder-box">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><polyline points="21 15 16 10 5 21"></polyline></svg>
                            </div>
                            <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                          </div>
                        </template>
                      </div>
                      <div v-if="sec.image && !isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                        <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link" @click="logAttachmentClickActivity({ attachment: getSectionImageSrc(sec), image_click_url: sec.image_click_url, drive_label: sec.image_text || sec.page_title, name: sec.page_title }, groupTitle)">
                          <span>{{ sec.image_text }}</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                        </a>
                      </div>
                    </div>
                  </template>
                </div>

                <!-- Text Content (Middle if both media, otherwise Right or Left based on media-right) -->
                <div v-if="hasAnySectionContent(sec)" class="custom-section-content">
                  <!-- Regular HTML Content -->
                  <div v-if="hasSectionContent(sec.content)" class="section-html-content">
                    <HnsExpandableContent 
                      :content="decodeHtml(sec.content)" 
                      :wordLimit="pageWordLimit" 
                      :mobileFactor="pageMobileFactor" 
                      :readMoreText="pageReadMoreText" 
                    >
                      <template #note v-if="getPriceItem(sec.section_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>

                  <!-- Customer Description Content -->
                  <div v-else-if="hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)" class="section-customer-desc">
                    <HnsExpandableContent 
                      :content="decodeHtml(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)" 
                      :wordLimit="pageWordLimit" 
                      :mobileFactor="pageMobileFactor" 
                      :readMoreText="pageReadMoreText" 
                      customClass="customer-desc-html"
                    >
                      <template #note v-if="getPriceItem(sec.section_code || sec.name || sec.page_title)?.short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title)?.selling_rate">
                        <div class="price-info-wrapper standalone-info">
                          <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                        </div>
                      </template>
                    </HnsExpandableContent>
                  </div>
                </div>

                <!-- Media Container 2 (Right by default when BOTH exist) -->
                <div v-if="hasBothSectionMedia(sec)" class="custom-section-media video-media">
                  <template v-if="getContainer2Type(sec) === 'pdf'">
                    <div class="custom-pdf-container">
                      <a :href="getSectionPdfUrl(sec)" target="_blank" rel="noopener noreferrer" class="custom-pdf-big-box" title="Click to open PDF" @click="logAttachmentClickActivity({ attachment: getSectionPdfUrl(sec), pdf_label: sec.page_title, name: sec.page_title }, groupTitle)">
                        <div class="pdf-big-icon-wrap">
                          <svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="pdf-file-svg">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                            <polyline points="14 2 14 8 20 8"></polyline>
                            <line x1="16" y1="13" x2="8" y2="13"></line>
                            <line x1="16" y1="17" x2="8" y2="17"></line>
                            <polyline points="10 9 9 9 8 9"></polyline>
                          </svg>
                          <span class="pdf-badge-tag">PDF</span>
                        </div>
                        <h4 class="pdf-big-title">{{ sec.page_title || getPdfFileName(getSectionPdfUrl(sec)) }}</h4>
                        <div class="pdf-big-btn">
                          <span>Click to view PDF</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                            <polyline points="15 3 21 3 21 9"></polyline>
                            <line x1="10" y1="14" x2="21" y2="3"></line>
                          </svg>
                        </div>
                      </a>
                    </div>
                  </template>
                  <template v-else-if="getContainer2Type(sec) === 'video'">
                    <video v-if="isDirectVideoFile(getSectionVideoSrc(sec))" controls playsinline class="custom-media-video-player" :src="getSectionVideoSrc(sec)">Your browser does not support the video tag.</video>
                    <iframe v-else :src="getEmbedUrl(getSectionVideoSrc(sec))" title="Video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
                  </template>
                  <template v-else-if="getContainer2Type(sec) === 'image'">
                    <div class="custom-media-card">
                      <div class="media-preview-container">
                        <a v-if="sec.image_click_url" :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="media-link-overlay" @click="logAttachmentClickActivity({ attachment: getSectionImageSrc(sec), image_click_url: sec.image_click_url, drive_label: sec.page_title, name: sec.page_title }, groupTitle)">
                          <img v-if="!isImageFailed(getSectionImageSrc(sec))" :src="getSectionImageSrc(sec)" :alt="sec.page_title || 'Image'" class="custom-media-img" @error="handleImageError(getSectionImageSrc(sec))" />
                          <div v-else class="media-placeholder-box">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><polyline points="21 15 16 10 5 21"></polyline></svg>
                            </div>
                            <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                          </div>
                        </a>
                        <template v-else>
                          <img v-if="!isImageFailed(getSectionImageSrc(sec))" :src="getSectionImageSrc(sec)" :alt="sec.page_title || 'Image'" class="custom-media-img" @error="handleImageError(getSectionImageSrc(sec))" />
                          <div v-else class="media-placeholder-box">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><polyline points="21 15 16 10 5 21"></polyline></svg>
                            </div>
                            <span class="placeholder-title">{{ sec.page_title || 'Image' }}</span>
                          </div>
                        </template>
                      </div>
                      <div v-if="sec.image && !isImageFailed(getSectionImageSrc(sec)) && sec.image_click_url && sec.image_text" class="image-text-link-wrapper">
                        <a :href="sec.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link" @click="logAttachmentClickActivity({ attachment: getSectionImageSrc(sec), image_click_url: sec.image_click_url, drive_label: sec.image_text || sec.page_title, name: sec.page_title }, groupTitle)">
                          <span>{{ sec.image_text }}</span>
                          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                        </a>
                      </div>
                    </div>
                  </template>
                </div>

              </div>

              <!-- Section Price Tag & Feedback (Bottom Right - Same as Tab & Regular Section) -->
              <div 
                v-if="(getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))) || isFeedbackAllowed"
                class="tab-price-bottom section-price-bottom"
              >
                <div class="price-badge" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title) && (getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate || (getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)))">
                  <template v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate">
                    <template v-if="hasSpecialDiscount(getPriceItem(sec.section_code || sec.name || sec.page_title))">
                      <span class="price-original">â‚¹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                      <span class="price-special">â‚¹{{ getFinalPrice(getPriceItem(sec.section_code || sec.name || sec.page_title)).toFixed(2) }}</span>
                      <span class="price-discount">({{ getDiscountPercentage(getPriceItem(sec.section_code || sec.name || sec.page_title)) }}% OFF)</span>
                    </template>
                    <template v-else>
                      <span class="price-selling">â‚¹{{ Number(getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate).toFixed(2) }}</span>
                    </template>
                  </template>

                  <div class="price-info-wrapper standalone-info" v-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description && !getPriceItem(sec.section_code || sec.name || sec.page_title).selling_rate && !hasSectionContent(getCustomerItem(sec.section_code || sec.name || sec.page_title)?.description)">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                    <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                  </div>
                  <div class="price-info-wrapper" v-else-if="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description">
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="price-info-icon"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                    <div class="price-info-tooltip" v-html="getPriceItem(sec.section_code || sec.name || sec.page_title).short_description"></div>
                  </div>
                </div>

                <!-- Feedback Pill Button -->
                <HnsFeedbackButton
                  v-if="isFeedbackAllowed"
                  :count="getSectionFeedbackCount(sec)"
                  @click="handleFeedbackBtnClick($event, sec, { section: sec.page_title || sec.section_code || sec.name, tab: '', attachment: '' })"
                />
              </div>
            </div>
          </template>

          <!-- General Links (Centered at top) -->
          <div class="attachment-general-links" v-if="groupData.general.length > 0" :id="'att-general-' + getSafeId(groupTitle)" :style="{ '--attachment-cols': selectedPage?.attachment_across_page || 2 }">
            <template v-for="file in groupData.general" :key="file.name">
                <div v-if="isImage(file)" class="attachment-image-block">
                  <div class="attachment-image-card">
                    <a v-if="file.image_click_url" :href="file.image_click_url" target="_blank" class="attachment-image-link" @click="logAttachmentClickActivity(file, groupTitle)">
                      <img 
                        v-if="!isImageFailed(file.attachment)" 
                        :src="file.attachment" 
                        :alt="file.drive_label || file.pdf_label || 'Attachment'" 
                        class="attachment-preview-img"
                        @error="handleImageError(file.attachment)"
                      />
                      <div v-else class="media-placeholder-box attachment-placeholder">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ file.drive_label || file.pdf_label || 'Attachment' }}</span>
                      </div>
                    </a>
                    <template v-else>
                      <img 
                        v-if="!isImageFailed(file.attachment)" 
                        :src="file.attachment" 
                        :alt="file.drive_label || file.pdf_label || 'Attachment'" 
                        class="attachment-preview-img standalone-img"
                        @error="handleImageError(file.attachment)"
                      />
                      <div v-else class="media-placeholder-box attachment-placeholder">
                        <div class="placeholder-icon-wrap">
                          <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                            <circle cx="8.5" cy="8.5" r="1.5"></circle>
                            <polyline points="21 15 16 10 5 21"></polyline>
                          </svg>
                        </div>
                        <span class="placeholder-title">{{ file.drive_label || file.pdf_label || 'Attachment' }}</span>
                      </div>
                    </template>
                    <div v-if="file.attachment && !isImageFailed(file.attachment) && file.image_click_url && file.image_text" class="image-text-link-wrapper">
                      <a :href="file.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link" @click="logAttachmentClickActivity(file, groupTitle)">
                        <span>{{ file.image_text }}</span>
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                      </a>
                    </div>
                    <div v-if="isFeedbackAllowed" class="attachment-card-feedback">
                      <HnsFeedbackButton
                        :count="getSectionFeedbackCount(file)"
                        @click="handleFeedbackBtnClick($event, file, { section: groupTitle || '', tab: '', attachment: file.drive_label || file.pdf_label || (typeof file.attachment === 'string' ? file.attachment.split('/').pop() : '') || file.name || '' })"
                      />
                    </div>
                  </div>
                </div>
                <div v-else class="attachment-link-container">
                  <a :href="file.attachment" target="_blank" class="attachment-link" @click="logAttachmentClickActivity(file, groupTitle)">
                    <span class="attachment-name">{{ file.drive_label || file.pdf_label || file.attachment.split('/').pop() }}</span>
                  </a>
                  <HnsFeedbackButton
                    v-if="isFeedbackAllowed"
                    :count="getSectionFeedbackCount(file)"
                    @click="handleFeedbackBtnClick($event, file, { section: groupTitle || '', tab: '', attachment: file.drive_label || file.pdf_label || (typeof file.attachment === 'string' ? file.attachment.split('/').pop() : '') || file.name || '' })"
                  />
                </div>
              </template>
          </div>

          <!-- Sub Groups (Columns) -->
          <div class="attachment-columns" :style="{ '--attachment-cols': Math.min(selectedPage?.attachment_across_page || 2, Object.keys(groupData.subGroups).length, getVisibleCount(groupTitle)) }" v-if="Object.keys(groupData.subGroups).length > 0">
              <div class="attachment-column" v-for="([subTitle, files]) in Object.entries(groupData.subGroups).slice(0, getVisibleCount(groupTitle))" :key="subTitle" :id="'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle)">
              <div class="column-header" :style="{ backgroundColor: selectedPage?.sub_group_title_color || '#118ab2' }">
                <h3>
                  <span>{{ subTitle }}</span>
                </h3>
                <HnsQrButton
                  variant="banner"
                  :groupName="groupTitle"
                  :tabName="subTitle"
                  :targetCode="'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle)"
                  :pageName="props.pageName"
                  :webCode="getActiveWebCode()"
                  :portalTitle="selectedPage?.title || selectedPage?.name"
                  :employeeName="employeeDisplayName"
                />
              </div>
              <div class="column-links">
                <template v-for="file in files" :key="file.name">
                    <div v-if="isImage(file)" class="attachment-image-block">
                      <div class="attachment-image-card">
                        <a v-if="file.image_click_url" :href="file.image_click_url" target="_blank" class="attachment-image-link" @click="logAttachmentClickActivity(file, groupTitle, subTitle)">
                          <img 
                            v-if="!isImageFailed(file.attachment)" 
                            :src="file.attachment" 
                            :alt="file.drive_label || file.pdf_label || 'Attachment'" 
                            class="attachment-preview-img"
                            @error="handleImageError(file.attachment)"
                          />
                          <div v-else class="media-placeholder-box attachment-placeholder">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                                <circle cx="8.5" cy="8.5" r="1.5"></circle>
                                <polyline points="21 15 16 10 5 21"></polyline>
                              </svg>
                            </div>
                            <span class="placeholder-title">{{ file.drive_label || file.pdf_label || 'Attachment' }}</span>
                          </div>
                        </a>
                        <template v-else>
                          <img 
                            v-if="!isImageFailed(file.attachment)" 
                            :src="file.attachment" 
                            :alt="file.drive_label || file.pdf_label || 'Attachment'" 
                            class="attachment-preview-img standalone-img"
                            @error="handleImageError(file.attachment)"
                          />
                          <div v-else class="media-placeholder-box attachment-placeholder">
                            <div class="placeholder-icon-wrap">
                              <svg class="placeholder-svg" xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                                <circle cx="8.5" cy="8.5" r="1.5"></circle>
                                <polyline points="21 15 16 10 5 21"></polyline>
                              </svg>
                            </div>
                            <span class="placeholder-title">{{ file.drive_label || file.pdf_label || 'Attachment' }}</span>
                          </div>
                        </template>
                        <div v-if="file.attachment && !isImageFailed(file.attachment) && file.image_click_url && file.image_text" class="image-text-link-wrapper">
                          <a :href="file.image_click_url" target="_blank" rel="noopener noreferrer" class="image-text-link" @click="logAttachmentClickActivity(file, groupTitle, subTitle)">
                            <span>{{ file.image_text }}</span>
                            <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="image-text-link-icon"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                          </a>
                        </div>

                      </div>
                    </div>
                    <div v-else class="attachment-link-container">
                      <a :href="file.attachment" target="_blank" class="attachment-link" @click="logAttachmentClickActivity(file, groupTitle, subTitle)">
                        <span class="attachment-name">{{ file.drive_label || file.pdf_label || file.attachment.split('/').pop() }}</span>
                      </a>

                    </div>
                  </template>
              </div>
            </div>
          </div>
          
          <div class="show-more-container" v-if="Object.keys(groupData.subGroups).length > getDisplayLimit()">
            <button @click="showMoreGroups(groupTitle, Object.keys(groupData.subGroups).length)" class="show-more-btn" v-if="getVisibleCount(groupTitle) < Object.keys(groupData.subGroups).length">
              Show More
            </button>
            <button @click="showLessGroups(groupTitle)" class="show-more-btn" v-if="getVisibleCount(groupTitle) > getDisplayLimit()" style="margin-left: 10px;">
              Show Less
            </button>
          </div>

          <!-- Attachment Group Feedback Bottom -->
          <div class="attachment-feedback-bottom">
            <HnsFeedbackButton
              v-if="isFeedbackAllowed"
              :count="getSectionFeedbackCount({ name: groupTitle, page_title: groupTitle, group_title: groupTitle })"
              @click="handleFeedbackBtnClick($event, { name: groupTitle, page_title: groupTitle, group_title: groupTitle }, { section: groupTitle || '', tab: '', attachment: '' })"
            />
          </div>
        </div>
      </template>
      </div>

      <!-- Optional Slot for Page-Specific Static Sections -->
      <slot name="after-sections"></slot>

        </main>
      </div>

      <!-- Floating Navigation Toggle Button (Desktop & Mobile) -->
      <button 
        v-if="navMenuItems.length > 0 && !isMobileDrawerOpen" 
        type="button" 
        class="hns-mobile-nav-toggle" 
        @click="handleToggleOpen"
        title="Open Sections Index"
      >
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="8" y1="6" x2="21" y2="6"></line>
          <line x1="8" y1="12" x2="21" y2="12"></line>
          <line x1="8" y1="18" x2="21" y2="18"></line>
          <line x1="3" y1="6" x2="3.01" y2="6"></line>
          <line x1="3" y1="12" x2="3.01" y2="12"></line>
          <line x1="3" y1="18" x2="3.01" y2="18"></line>
        </svg>
        <span>Sections Index ({{ totalNavChildrenCount }})</span>
      </button>

      <!-- Mobile Drawer Backdrop -->
      <div 
        v-if="isMobileDrawerOpen" 
        class="hns-mobile-drawer-backdrop" 
        @click="isMobileDrawerOpen = false"
      ></div>

      </div>
      </div>
      </div>
    </transition>

    <!-- Feedback Modal Popup -->
    <HnsFeedbackModal
      :isOpen="isFeedbackModalOpen"
      :initialTab="initialFeedbackModalTab"
      :initialHistory="userFeedbacks"
      :tabCode="activeFeedbackTab?.tab_code || ''"
      :tabTitle="activeFeedbackTab?.page_title || ''"
      :webPage="selectedPage?.title || selectedPage?.name || props.pageName || ''"
      :section="activeFeedbackTab?.section || ''"
      :tab="activeFeedbackTab?.tab || ''"
      :attachment="activeFeedbackTab?.attachment || ''"
      :loginUser="effectiveLoginUser"
      :primaryColor="selectedPage?.group_title_color || '#1e3a8a'"
      :secondaryColor="selectedPage?.sub_group_title_color || '#118ab2'"
      :webCode="getEffectiveWebCode()"
      :optionType="selectedPage?.option_type || 'Rating (Star)'"
      @close="closeFeedbackModal"
      @history-updated="(list) => { userFeedbacks = list }"
    />
  </div>
</template>

<script setup>
import { ref, watch, onMounted, onUnmounted, computed, nextTick } from 'vue'
import { showError } from '../utils/toastHandler'
import {
  getFeedbackContact,
  setFeedbackContact,
  getGlobalSessionToken,
  setGlobalSession,
  clearGlobalSession,
  getGlobalUser,
  getGlobalUserData,
  clearStoredWebCode,
  setStoredWebCode,
  getStoredWebCode,
  extractWebCodeFromUrl,
  extractDynamicPasswordFromUrl,
  getDynamicUrlDetails,
  getSessionPartyWebCode,
  ensureWebCodeInUrl
} from '../utils/cookieHandler'
import { collectLogData } from '../utils/activityTracker'
import HnsExpandableContent from './HnsExpandableContent.vue'
import HnsFeedbackModal from './HnsFeedbackModal.vue'
import HnsFeedbackButton from './HnsFeedbackButton.vue'
import HnsQrButton from './HnsQrButton.vue'
import HnsTabAnswerBox from './HnsTabAnswerBox.vue'

const getActiveHorizontalTab = (group) => {
  if (!group?.horizontal?.length) return null
  const idx = activeHorizontalIndices.value[group.name] ?? 0
  return group.horizontal[idx >= 0 ? idx : 0] || null
}

const getActiveVerticalTab = (group) => {
  if (!group?.vertical?.length) return null
  const idx = activeVerticalIndices.value[group.name] ?? 0
  return group.vertical[idx >= 0 ? idx : 0] || null
}

const isFeedbackModalOpen = ref(false)
const activeFeedbackTab = ref(null)
const initialFeedbackModalTab = ref('form')
const userFeedbacks = ref([])

const openFeedbackModal = (item, tab = 'form', extra = {}) => {
  if (!item) return

  let sectionName = extra.section || ''
  let tabName = extra.tab || ''
  let attachmentName = extra.attachment || ''

  if (!sectionName && !tabName && !attachmentName) {
    if (item.attachment || item.file_url || item.drive_label || item.pdf_label) {
      attachmentName = item.drive_label || item.pdf_label || (typeof item.attachment === 'string' ? item.attachment.split('/').pop() : '') || item.name || ''
      sectionName = item.group_title || ''
    } else if (item.tab_code || item.tab_title) {
      tabName = item.tab_code || item.page_title || item.name || ''
      sectionName = item.group_title || item.group_name || ''
    } else if (item.section_code) {
      sectionName = item.section_code || item.page_title || item.name || ''
    } else if (item.group_title) {
      sectionName = item.group_title
    } else {
      sectionName = item.page_title || item.name || ''
    }
  }

  activeFeedbackTab.value = {
    tab_code: item.tab_code || item.section_code || item.name || '',
    page_title: item.page_title || item.drive_label || item.pdf_label || item.group_title || (typeof item.attachment === 'string' ? item.attachment.split('/').pop() : '') || 'Feedback',
    section: sectionName,
    tab: tabName,
    attachment: attachmentName
  }
  initialFeedbackModalTab.value = tab
  isFeedbackModalOpen.value = true
}

const closeFeedbackModal = () => {
  isFeedbackModalOpen.value = false
  activeFeedbackTab.value = null
  initialFeedbackModalTab.value = 'form'
}

const handleFeedbackBtnClick = (event, item, extra = {}) => {
  const isBadgeClick = event?.target && Boolean(event.target.closest('.feedback-btn-count'))
  const tab = isBadgeClick ? 'history' : 'form'
  openFeedbackModal(item, tab, extra)
}

let isFetchingUserFeedbacks = false
let lastFetchedFeedbackEmail = ''
let lastFetchedFeedbackTime = 0

const fetchUserFeedbackHistory = async (force = false) => {
  try {
    let emailToFetch = ''
    if (selectedPage.value?.login_user?.email) {
      emailToFetch = selectedPage.value.login_user.email.trim()
    } else if (getGlobalUser() && getGlobalUser().includes('@')) {
      emailToFetch = getGlobalUser().trim()
    } else {
      const { email } = getFeedbackContact()
      if (email) {
        emailToFetch = email.trim()
      }
    }

    if (!emailToFetch || !emailToFetch.includes('@')) {
      return
    }

    const now = Date.now()
    if (!force && isFetchingUserFeedbacks) return
    if (!force && lastFetchedFeedbackEmail === emailToFetch && (now - lastFetchedFeedbackTime < 2500)) {
      return
    }

    isFetchingUserFeedbacks = true
    lastFetchedFeedbackEmail = emailToFetch
    lastFetchedFeedbackTime = now

    const url = `/api/method/employee_management.api.get_user_feedback_history?email=${encodeURIComponent(emailToFetch)}`
    const res = await fetch(url, {
      method: 'GET',
      headers: { 'Accept': 'application/json' }
    })
    const data = await res.json()
    if (res.ok && data.message && Array.isArray(data.message)) {
      userFeedbacks.value = data.message
    }
  } catch (e) {
  } finally {
    isFetchingUserFeedbacks = false
  }
}

const normalizeFeedbackStr = (val) => {
  if (!val) return ''
  return String(val)
    .trim()
    .toLowerCase()
    .replace(/[_\-\s]+/g, ' ')
}

const getSectionFeedbackCount = (item) => {
  if (!item || !userFeedbacks.value || userFeedbacks.value.length === 0) return 0
  const itemCode = normalizeFeedbackStr(item.tab_code || item.section_code || item.name)
  const itemTitle = normalizeFeedbackStr(item.page_title || item.drive_label || item.pdf_label || item.group_title || (typeof item.attachment === 'string' ? item.attachment.split('/').pop() : ''))

  if (!itemCode && !itemTitle) return 0

  return userFeedbacks.value.filter(fb => {
    const fbCode = normalizeFeedbackStr(fb.tab_code)
    const fbTitle = normalizeFeedbackStr(fb.tab_title)
    if (itemCode && (itemCode === fbCode || itemCode === fbTitle)) return true
    if (itemTitle && (itemTitle === fbCode || itemTitle === fbTitle)) return true
    return false
  }).length
}

const props = defineProps({
  pageName: {
    type: String,
    required: true
  },
  initialPageData: {
    type: Object,
    default: null
  },
  token: {
    type: String,
    default: ''
  },
  webCode: {
    type: String,
    default: ''
  }
})

const emit = defineEmits(['logout'])

const loading = ref(false)
const error = ref(null)
const selectedPage = ref(null)
const priceListMap = ref({})

const pageDynamicStyles = computed(() => {
  const groupColor = selectedPage.value?.group_title_color?.trim() || '#1e3a8a'
  const subGroupColor = selectedPage.value?.sub_group_title_color?.trim() || '#118ab2'
  return {
    '--group-title-color': groupColor,
    '--section-title-color': groupColor,
    '--sub-group-title-color': subGroupColor,
    '--section-subtitle-color': subGroupColor,
    '--tabs-color': groupColor,
    '--tabs-active-color': groupColor,
    '--tabs-sub-color': subGroupColor,
  }
})

const getResolvedGroupName = (rawName) => {
  if (!rawName) return ''
  if (selectedPage.value?.group_name_map && selectedPage.value.group_name_map[rawName]) {
    return selectedPage.value.group_name_map[rawName]
  }
  return rawName
}

const getGroupSortOrder = (groupName, rawGroupName = null, category = null) => {
  const cat = (category || '').trim().toLowerCase()
  let map = selectedPage.value?.group_sort_order_map || {}
  if (cat === 'section' && selectedPage.value?.section_group_sort_order_map) {
    map = selectedPage.value.section_group_sort_order_map
  } else if (cat === 'tab' && selectedPage.value?.tab_group_sort_order_map) {
    map = selectedPage.value.tab_group_sort_order_map
  } else if (cat === 'attachment' && selectedPage.value?.attachment_group_sort_order_map) {
    map = selectedPage.value.attachment_group_sort_order_map
  }

  if (rawGroupName && map[rawGroupName] !== undefined) {
    const val = Number(map[rawGroupName])
    if (!isNaN(val) && val > 0) return val
  }
  if (groupName && map[groupName] !== undefined) {
    const val = Number(map[groupName])
    if (!isNaN(val) && val > 0) return val
  }
  const meta = selectedPage.value?.groups_meta || []
  const found = meta.find(g => {
    const catMatch = !cat || !g.category || g.category.trim().toLowerCase() === cat
    const nameMatch = g.name === rawGroupName || g.name === groupName || g.group_name === groupName || g.group_name === rawGroupName
    return catMatch && nameMatch
  })
  if (found && found.sort_order !== undefined) {
    const val = Number(found.sort_order)
    if (!isNaN(val) && val > 0) return val
  }
  return null
}

const sortChildItems = (items) => {
  if (!items || !Array.isArray(items)) return []
  return [...items].sort((a, b) => {
    const orderA = Number(a.sort_order || 0)
    const orderB = Number(b.sort_order || 0)
    const hasA = !isNaN(orderA) && orderA > 0
    const hasB = !isNaN(orderB) && orderB > 0
    if (hasA && hasB) {
      if (orderA !== orderB) return orderA - orderB
      return Number(a.idx || 0) - Number(b.idx || 0)
    }
    if (hasA && !hasB) return -1
    if (!hasA && hasB) return 1
    return Number(a.idx || 0) - Number(b.idx || 0)
  })
}

const sortGroupKeys = (keys, rawNameMap = {}, category = null) => {
  if (!keys || !Array.isArray(keys)) return []
  return [...keys].sort((keyA, keyB) => {
    const rawA = rawNameMap[keyA] || keyA
    const rawB = rawNameMap[keyB] || keyB
    const orderA = getGroupSortOrder(keyA, rawA, category)
    const orderB = getGroupSortOrder(keyB, rawB, category)
    const hasA = orderA !== null && orderA > 0
    const hasB = orderB !== null && orderB > 0
    if (hasA && hasB) {
      if (orderA !== orderB) return orderA - orderB
    }
    if (hasA && !hasB) return -1
    if (!hasA && hasB) return 1
    return 0
  })
}
const failedImages = ref(new Set())
const isDeactivated = ref(false)
const isProtected = ref(false)
const isAuthorized = ref(true)
const enteredUsername = ref('')
const enteredPassword = ref('')
const passwordError = ref('')
const showPassword = ref(false)
const authenticating = ref(false)

const pageWordLimit = computed(() => {
  const limit = selectedPage.value?.content_word_limit
  return limit !== undefined && limit !== null ? Number(limit) : 0
})

const pageMobileFactor = computed(() => {
  const factor = selectedPage.value?.content_word_mobile_factor
  return factor !== undefined && factor !== null ? Number(factor) : 1
})

const pageReadMoreText = computed(() => {
  return selectedPage.value?.read_more_text || ''
})


const isUserLoginRequired = computed(() => {
  const code = getEffectiveWebCode()
  const prot = selectedPage.value?.protection_type || props.initialPageData?.protection_type
  return Boolean(code || prot === 'user' || prot === 'employee' || prot === 'customer')
})

const passwordPlaceholder = computed(() => {
  if (selectedPage.value?.protection_type === 'customer' || selectedPage.value?.protection_type === 'employee') {
    return 'Enter your password'
  }
  if (selectedPage.value?.protection_type === 'web_page') {
    return 'Enter page password'
  }
  return 'Enter password'
})

const passwordScreenDesc = computed(() => {
  return 'Please enter your email address or username and password to access this page.'
})

const submitButtonText = computed(() => {
  return 'Login'
})

const getEnforcedPartyWebCode = () => {
  if (!getGlobalSessionToken()) return ''
  if (selectedPage.value?.enforced_web_code) {
    return String(selectedPage.value.enforced_web_code).trim()
  }
  const pageKey = props.pageName || selectedPage.value?.route || selectedPage.value?.name || ''
  return getSessionPartyWebCode(pageKey)
}

const getEffectiveWebCode = () => {
  const urlCode = extractWebCodeFromUrl(props.token)
  if (urlCode) {
    return urlCode
  }
  return getEnforcedPartyWebCode()
}

const getActiveWebCode = () => {
  return getEffectiveWebCode()
}

const employeeDisplayName = computed(() => {
  return selectedPage.value?.customer_name || selectedPage.value?.employee_name || ''
})

const firstHeaderInfo = computed(() => {
  const blocks = []

  const secKeys = Object.keys(groupedSections.value || {})
  if (secKeys.length > 0) {
    const validGroup = secKeys.find(k => k && k !== 'Default Group')
    const sortOrder = Number(selectedPage.value?.section_sort_order ?? 1)
    if (validGroup) {
      blocks.push({
        type: 'section',
        key: validGroup,
        order: isNaN(sortOrder) ? 1 : sortOrder,
        domIndex: 1
      })
    } else {
      for (const k of secKeys) {
        const secs = groupedSections.value[k] || []
        const firstSec = secs.find(s => s && s.page_title && isDisplayed(s))
        if (firstSec) {
          blocks.push({
            type: 'section_sub',
            key: firstSec.page_title || firstSec.name,
            order: isNaN(sortOrder) ? 1 : sortOrder,
            domIndex: 1
          })
          break
        }
      }
    }
  }

  const tabs = groupedTabs.value || []
  if (tabs.length > 0) {
    const validTabGroup = tabs.find(g => g && g.name && g.name !== 'Default Group')
    const sortOrder = Number(selectedPage.value?.tab_sort_order ?? 2)
    if (validTabGroup) {
      blocks.push({
        type: 'tab',
        key: validTabGroup.name,
        order: isNaN(sortOrder) ? 2 : sortOrder,
        domIndex: 2
      })
    }
  }

  const attKeys = Object.keys(groupedAttachments.value || {})
  if (attKeys.length > 0) {
    const validAttGroup = attKeys.find(k => k && k !== 'Attachments' && k !== 'General')
    const sortOrder = Number(selectedPage.value?.attachment_sort_order ?? 3)
    if (validAttGroup) {
      blocks.push({
        type: 'attachment',
        key: validAttGroup,
        order: isNaN(sortOrder) ? 3 : sortOrder,
        domIndex: 3
      })
    }
  }

  if (blocks.length === 0) return null

  blocks.sort((a, b) => {
    if (a.order !== b.order) return a.order - b.order
    return a.domIndex - b.domIndex
  })

  return blocks[0]
})

const isFirstHeader = (type, key) => {
  if (hasValidPageTitle.value) return false
  if (!firstHeaderInfo.value) return false
  return firstHeaderInfo.value.type === type && firstHeaderInfo.value.key === key
}

const formatHeaderTitle = (title, isFirst) => {
  if (!title) return ''
  const empName = employeeDisplayName.value
  if (isFirst && empName) {
    if (title.toLowerCase().endsWith(empName.toLowerCase())) {
      return title
    }
    return `${title} - ${empName}`
  }
  return title
}

const hasValidPageTitle = computed(() => {
  return Boolean(selectedPage.value?.page_title && String(selectedPage.value.page_title).trim())
})

const effectivePageTitle = computed(() => {
  return hasValidPageTitle.value ? String(selectedPage.value.page_title).trim() : ''
})

const displayPageTitle = computed(() => {
  if (!hasValidPageTitle.value) return ''
  return formatHeaderTitle(selectedPage.value.page_title.trim(), true)
})



watch(
  [() => (selectedPage.value?.page_title || selectedPage.value?.title), employeeDisplayName],
  ([title, empName]) => {
    if (title) {
      document.title = empName ? `${title} - ${empName}` : title
    }
  },
  { immediate: true }
)

const isFeedbackAllowed = computed(() => {
  return Boolean(Number(selectedPage.value?.feedback_allow) === 1 || selectedPage.value?.feedback_allow === true)
})

watch(
  () => [selectedPage.value?.name, selectedPage.value?.login_user?.email, isFeedbackAllowed.value],
  ([pageName, email, allowed], oldValues) => {
    const [oldPageName, oldEmail, oldAllowed] = oldValues || []
    if (allowed && pageName && (pageName !== oldPageName || email !== oldEmail || allowed !== oldAllowed)) {
      fetchUserFeedbackHistory()
    }
  },
  { immediate: true }
)

const hasSpecialDiscount = (priceItem) => {
  if (!priceItem || !priceItem.selling_rate) return false
  return Boolean(Number(priceItem.special_discount) > 0)
}

const getFinalPrice = (priceItem) => {
  if (!priceItem || !priceItem.selling_rate) return 0
  const rate = Number(priceItem.selling_rate) || 0
  const discount = Number(priceItem.special_discount) || 0
  return Math.max(0, rate - discount)
}

const getDiscountPercentage = (priceItem) => {
  if (!priceItem || !priceItem.selling_rate || !priceItem.special_discount) return 0
  const rate = Number(priceItem.selling_rate) || 0
  const discount = Number(priceItem.special_discount) || 0
  if (rate <= 0) return 0
  return Math.round((discount / rate) * 100)
}

const isHorizontalTabActive = (groupName, idx) => {
  if (activeHorizontalIndices.value[groupName] === undefined) {
    return idx === 0
  }
  return activeHorizontalIndices.value[groupName] === idx
}

const toggleHorizontalTab = (groupName, idx) => {
  const current = activeHorizontalIndices.value[groupName] ?? 0
  if (current === idx) {
    activeHorizontalIndices.value[groupName] = -1
  } else {
    activeHorizontalIndices.value[groupName] = idx
    const childId = `tab-item-${getSafeId(groupName)}-h-${idx}`
    activeNavId.value = childId
    const tabItem = groupedTabs.value.find(g => g.name === groupName)?.horizontal?.[idx]
    const tabCode = tabItem?.tab_code || tabItem?.name
    if (tabCode) {
      updateUrlHash(tabCode)
    }
  }
}

const isVerticalTabActive = (groupName, idx) => {
  if (activeVerticalIndices.value[groupName] === undefined) {
    return idx === 0
  }
  return activeVerticalIndices.value[groupName] === idx
}

const toggleVerticalTab = (groupName, idx) => {
  const current = activeVerticalIndices.value[groupName] ?? 0
  if (current === idx) {
    activeVerticalIndices.value[groupName] = -1
  } else {
    activeVerticalIndices.value[groupName] = idx
    const childId = `tab-item-${getSafeId(groupName)}-v-${idx}`
    activeNavId.value = childId
    const tabItem = groupedTabs.value.find(g => g.name === groupName)?.vertical?.[idx]
    const tabCode = tabItem?.tab_code || tabItem?.name
    if (tabCode) {
      updateUrlHash(tabCode)
    }
  }
}

const getPriceItem = (code) => {
  if (!code || !priceListMap.value) return null
  const map = priceListMap.value
  if (map[code]) return map[code]
  const str = String(code).trim()
  if (map[str]) return map[str]
  const lower = str.toLowerCase()
  if (map[lower]) return map[lower]
  const snake = lower.replace(/[-\s]+/g, '_')
  if (map[snake]) return map[snake]
  const slug = lower.replace(/[\s_]+/g, '-')
  if (map[slug]) return map[slug]
  const space = lower.replace(/[_-]+/g, ' ')
  if (map[space]) return map[space]
  for (const k of Object.keys(map)) {
    const kLower = k.toLowerCase()
    if (kLower === lower || kLower.replace(/[-\s]+/g, '_') === snake) {
      return map[k]
    }
  }
  return null
}

const getCustomerItem = (tabCode) => {
  return getPriceItem(tabCode)
}

const isDisplayed = (item) => {
  if (!item) return false
  if (item.is_display === 0 || item.is_display === '0' || item.is_display === false) return false
  return true
}

const hasSectionContent = (content) => {
  if (!content) return false
  if (typeof content !== 'string') return Boolean(content)
  const trimmed = content.trim()
  if (!trimmed) return false
  if (/<(img|iframe|video|svg|object|embed|audio|table|canvas|hr|picture|button|input)[\s>/]/i.test(trimmed)) {
    return true
  }
  const stripped = trimmed
    .replace(/<[^>]*>/g, '')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&#160;/gi, ' ')
    .replace(/[\s\u200B\uFEFF\u00A0]+/g, ' ')
    .trim()
  return stripped.length > 0
}

const hasAnySectionContent = (sec) => {
  if (!sec) return false
  if (hasSectionContent(sec.content)) return true
  const custItem = getCustomerItem(sec.section_code || sec.name || sec.page_title)
  return Boolean(custItem && hasSectionContent(custItem.description))
}

const isShowAnswerEnabled = computed(() => {
  const val = selectedPage.value?.show_answer
  return val === 1 || val === '1' || val === true
})

const isShowExplanationEnabled = computed(() => {
  const val = selectedPage.value?.show_explanation
  return val === 1 || val === '1' || val === true
})

const getVisibleTabAnswer = (tab) => {
  if (!tab || !isShowAnswerEnabled.value) return ''
  return tab.answer ? String(tab.answer).trim() : ''
}

const getVisibleTabExplanation = (tab) => {
  if (!tab || !isShowExplanationEnabled.value) return ''
  return tab.explanation ? String(tab.explanation).trim() : ''
}

const hasTabAnswerOrExplanation = (tab) => {
  return Boolean(getVisibleTabAnswer(tab) || getVisibleTabExplanation(tab))
}

const hasAnyTabContent = (tab) => {
  if (!tab) return false
  if (hasSectionContent(tab.content)) return true
  if (hasTabAnswerOrExplanation(tab)) return true
  const custItem = getCustomerItem(tab.tab_code || tab.name || tab.page_title)
  return Boolean(custItem && hasSectionContent(custItem.description))
}

const isPdfFile = (src) => {
  if (!src) return false
  const clean = String(src).split('?')[0].toLowerCase()
  return clean.endsWith('.pdf')
}

const isDirectVideoFile = (src) => {
  if (!src) return false
  const lower = String(src).split('?')[0].toLowerCase()
  return lower.endsWith('.mp4') || lower.endsWith('.webm') || lower.endsWith('.ogg') || lower.endsWith('.mov') || lower.endsWith('.mkv')
}

const getSectionPdfUrl = (sec) => {
  if (!sec) return ''
  const mt = sec.media_type ? String(sec.media_type).trim().toLowerCase() : ''
  if (mt === 'pdf' && sec.image) return sec.image
  const candidates = [sec.image, sec.attachment_pdf, sec.attachment]
  for (const c of candidates) {
    if (c && isPdfFile(c)) return c
  }
  return ''
}

const isSectionPdf = (sec) => {
  return Boolean(getSectionPdfUrl(sec))
}

const getSectionVideoSrc = (sec) => {
  if (!sec) return ''
  if (sec.video_url) return sec.video_url
  const candidates = [sec.image, sec.attachment]
  for (const c of candidates) {
    if (c && isDirectVideoFile(c)) return c
  }
  return ''
}

const isSectionVideo = (sec) => {
  if (!sec) return false
  if (sec.video_url && getEmbedUrl(sec.video_url)) return true
  return Boolean(getSectionVideoSrc(sec))
}

const getSectionImageSrc = (sec) => {
  if (!sec) return ''
  if (sec.media_type && String(sec.media_type).trim().toLowerCase() === 'pdf') return ''
  const candidates = [sec.image, sec.attachment]
  for (const c of candidates) {
    if (c && !isPdfFile(c) && !isDirectVideoFile(c)) return c
  }
  return ''
}

const isSectionImage = (sec) => {
  return Boolean(getSectionImageSrc(sec))
}

const isMediaRight = (sec) => {
  if (!sec || !sec.imagevideo_position) return false
  return String(sec.imagevideo_position).trim().toLowerCase() === 'right'
}

const getEffectiveMediaType = (sec) => {
  if (!sec) return 'none'
  const mt = sec.media_type ? String(sec.media_type).trim().toLowerCase() : ''
  if (mt === 'video' && isSectionVideo(sec)) return 'video'
  if (mt === 'pdf' && isSectionPdf(sec)) return 'pdf'
  if (mt === 'image' && isSectionImage(sec)) return 'image'
  
  if (isSectionPdf(sec)) return 'pdf'
  if (isSectionVideo(sec)) return 'video'
  if (isSectionImage(sec)) return 'image'
  
  if (mt === 'video') return 'video'
  if (mt === 'pdf') return 'pdf'
  if (mt === 'image') return 'image'
  return 'none'
}

const hasBothSectionMedia = (sec) => {
  if (!sec) return false
  const hasFirst = Boolean(getSectionPdfUrl(sec) || getSectionImageSrc(sec))
  const hasSecond = Boolean(isSectionVideo(sec))
  return hasFirst && hasSecond
}

const hasSectionMedia = (sec) => {
  if (!sec) return false
  return Boolean(getSectionPdfUrl(sec) || getSectionImageSrc(sec) || isSectionVideo(sec))
}

const getOtherMediaType = (sec) => {
  return isSectionPdf(sec) ? 'pdf' : 'image'
}

const getContainer1Type = (sec) => {
  if (!sec) return 'none'
  if (hasBothSectionMedia(sec)) {
    const mt = sec.media_type ? String(sec.media_type).trim().toLowerCase() : ''
    const right = isMediaRight(sec)
    if (mt === 'video') {
      return right ? getOtherMediaType(sec) : 'video'
    } else if (mt === 'pdf' || mt === 'image') {
      return right ? 'video' : mt
    } else {
      return right ? 'video' : getOtherMediaType(sec)
    }
  }
  return getEffectiveMediaType(sec)
}

const getContainer2Type = (sec) => {
  if (!sec || !hasBothSectionMedia(sec)) return 'none'
  const mt = sec.media_type ? String(sec.media_type).trim().toLowerCase() : ''
  const right = isMediaRight(sec)
  if (mt === 'video') {
    return right ? 'video' : getOtherMediaType(sec)
  } else if (mt === 'pdf' || mt === 'image') {
    return right ? mt : 'video'
  } else {
    return right ? getOtherMediaType(sec) : 'video'
  }
}

const handleImageError = (imgSrc) => {
  if (imgSrc) {
    failedImages.value.add(imgSrc)
    failedImages.value = new Set(failedImages.value)
  }
}

const isImageFailed = (imgSrc) => {
  return !imgSrc || failedImages.value.has(imgSrc)
}

const groupedSections = computed(() => {
  const groups = {}
  const rawGroupNames = {}
  const rawSections = selectedPage.value?.sections || selectedPage.value?.section
  if (rawSections && Array.isArray(rawSections)) {
    rawSections.forEach(sec => {
      const isTabSec = Boolean(Number(sec.is_tab_section || 0))
      const isAttSec = Boolean(Number(sec.is_attachment_section || 0))
      if (isDisplayed(sec) && !isTabSec && !isAttSec) {
        const rawGroup = sec.section_group || 'Default Group'
        const groupName = getResolvedGroupName(rawGroup) || 'Default Group'
        if (!groups[groupName]) {
          groups[groupName] = []
          rawGroupNames[groupName] = rawGroup
        }
        groups[groupName].push(sec)
      }
    })
  }

  const sortedKeys = sortGroupKeys(Object.keys(groups), rawGroupNames, 'Section')
  const orderedGroups = {}
  sortedKeys.forEach(k => {
    orderedGroups[k] = sortChildItems(groups[k])
  })
  return orderedGroups
})

const tabSectionsMap = computed(() => {
  const map = {}
  const rawSections = selectedPage.value?.sections || selectedPage.value?.section
  if (rawSections && Array.isArray(rawSections)) {
    rawSections.forEach(sec => {
      const isTabSec = Boolean(Number(sec.is_tab_section || 0))
      if (!isTabSec || !isDisplayed(sec)) return
      const rawTg = (sec.tab_group || '').trim()
      if (!rawTg) return
      const resolvedTg = (getResolvedGroupName(rawTg) || '').trim()

      const addKey = (k) => {
        if (!k) return
        if (!map[k]) map[k] = []
        if (!map[k].includes(sec)) map[k].push(sec)
      }

      addKey(rawTg)
      if (resolvedTg) addKey(resolvedTg)
    })
  }
  Object.keys(map).forEach(k => {
    map[k] = sortChildItems(map[k])
  })
  return map
})

const getTabSections = (groupName, rawGroupName) => {
  const map = tabSectionsMap.value || {}
  const list = []
  if (groupName && map[groupName]) list.push(...map[groupName])
  if (rawGroupName && map[rawGroupName]) list.push(...map[rawGroupName])
  if (list.length > 0) return sortChildItems(Array.from(new Set(list)))

  const rawSections = selectedPage.value?.sections || selectedPage.value?.section || []
  const filtered = rawSections.filter(sec => {
    const isTabSec = Boolean(Number(sec.is_tab_section || 0))
    if (!isTabSec || !isDisplayed(sec)) return false
    const rawTg = (sec.tab_group || '').trim()
    if (!rawTg) return false
    const resolvedTg = (getResolvedGroupName(rawTg) || '').trim()
    const targetName = (groupName || '').trim()
    const targetRaw = (rawGroupName || '').trim()
    return (
      (targetName && (rawTg.toLowerCase() === targetName.toLowerCase() || resolvedTg.toLowerCase() === targetName.toLowerCase())) ||
      (targetRaw && (rawTg.toLowerCase() === targetRaw.toLowerCase() || resolvedTg.toLowerCase() === targetRaw.toLowerCase()))
    )
  })
  return sortChildItems(filtered)
}

const attachmentSectionsMap = computed(() => {
  const map = {}
  const rawSections = selectedPage.value?.sections || selectedPage.value?.section
  if (rawSections && Array.isArray(rawSections)) {
    rawSections.forEach(sec => {
      const isAttSec = Boolean(Number(sec.is_attachment_section || 0))
      if (!isAttSec || !isDisplayed(sec)) return
      const rawAg = (sec.attachment_group || '').trim()
      if (!rawAg) return
      const resolvedAg = (getResolvedGroupName(rawAg) || '').trim()

      const addKey = (k) => {
        if (!k) return
        if (!map[k]) map[k] = []
        if (!map[k].includes(sec)) map[k].push(sec)
      }

      addKey(rawAg)
      if (resolvedAg) addKey(resolvedAg)
    })
  }
  Object.keys(map).forEach(k => {
    map[k] = sortChildItems(map[k])
  })
  return map
})

const getAttachmentSections = (groupTitle, rawGroupTitle) => {
  const map = attachmentSectionsMap.value || {}
  const list = []
  if (groupTitle && map[groupTitle]) list.push(...map[groupTitle])
  if (rawGroupTitle && map[rawGroupTitle]) list.push(...map[rawGroupTitle])
  if (list.length > 0) return sortChildItems(Array.from(new Set(list)))

  const rawSections = selectedPage.value?.sections || selectedPage.value?.section || []
  const filtered = rawSections.filter(sec => {
    const isAttSec = Boolean(Number(sec.is_attachment_section || 0))
    if (!isAttSec || !isDisplayed(sec)) return false
    const rawAg = (sec.attachment_group || '').trim()
    if (!rawAg) return false
    const resolvedAg = (getResolvedGroupName(rawAg) || '').trim()
    const targetName = (groupTitle || '').trim()
    const targetRaw = (rawGroupTitle || '').trim()
    return (
      (targetName && (rawAg.toLowerCase() === targetName.toLowerCase() || resolvedAg.toLowerCase() === targetName.toLowerCase())) ||
      (targetRaw && (rawAg.toLowerCase() === targetRaw.toLowerCase() || resolvedAg.toLowerCase() === targetRaw.toLowerCase()))
    )
  })
  return sortChildItems(filtered)
}

const groupedAttachments = computed(() => {
    const groups = {}
    const rawGroupNames = {}
    if (selectedPage.value && selectedPage.value.attachment && Array.isArray(selectedPage.value.attachment)) {
      selectedPage.value.attachment.forEach(att => {
        if (!isDisplayed(att)) return;
        const rawGroup = att.group_title || 'Attachments'
        const groupTitle = getResolvedGroupName(rawGroup) || 'Attachments'
        if (!groups[groupTitle]) {
          groups[groupTitle] = {
            name: groupTitle,
            rawName: rawGroup,
            general: [],
            subGroups: {}
          }
          rawGroupNames[groupTitle] = rawGroup
        }
        
        if (att.group_sub_title) {
          if (!groups[groupTitle].subGroups[att.group_sub_title]) {
            groups[groupTitle].subGroups[att.group_sub_title] = []
          }
          groups[groupTitle].subGroups[att.group_sub_title].push(att)
        } else {
          groups[groupTitle].general.push(att)
        }
      })
    }

    Object.keys(attachmentSectionsMap.value || {}).forEach(grp => {
      const resolved = getResolvedGroupName(grp) || grp
      if (!groups[resolved]) {
        groups[resolved] = {
          name: resolved,
          rawName: grp,
          general: [],
          subGroups: {}
        }
        rawGroupNames[resolved] = grp
      }
    })

    const finalGroups = {}
    Object.keys(groups).forEach(key => {
      const g = groups[key]
      const secList = getAttachmentSections(key)
      if (g.general.length > 0 || Object.keys(g.subGroups).length > 0 || secList.length > 0) {
        g.general = sortChildItems(g.general)
        Object.keys(g.subGroups).forEach(subK => {
          g.subGroups[subK] = sortChildItems(g.subGroups[subK])
        })
        finalGroups[key] = g
      }
    })

    const sortedKeys = sortGroupKeys(Object.keys(finalGroups), rawGroupNames, 'Attachment')
    const orderedFinalGroups = {}
    sortedKeys.forEach(k => {
      orderedFinalGroups[k] = finalGroups[k]
    })
    return orderedFinalGroups
  })

  const decodeHtml = (html) => {
    if (!html) return html;
    const txt = document.createElement("textarea");
    txt.innerHTML = html;
    return txt.value;
  }

  const getEmbedUrl = (rawUrl) => {
  if (!rawUrl) return null;
  let url = rawUrl.trim();
  
  if (url.includes('<iframe')) {
    const match = url.match(/src=["'](.*?)["']/);
    if (match && match[1]) {
      url = match[1];
    } else {
      return null;
    }
  }

  // Google Drive video / file preview embed
  if (url.includes('drive.google.com') || url.includes('docs.google.com')) {
    const fileMatch = url.match(/\/file\/d\/([a-zA-Z0-9_-]+)/);
    if (fileMatch && fileMatch[1]) {
      return `https://drive.google.com/file/d/${fileMatch[1]}/preview`;
    }
    const idMatch = url.match(/[?&]id=([a-zA-Z0-9_-]+)/);
    if (idMatch && idMatch[1]) {
      return `https://drive.google.com/file/d/${idMatch[1]}/preview`;
    }
  }

  if (url.includes('youtube.com/shorts/')) {
    const match = url.match(/shorts\/([a-zA-Z0-9_-]+)/);
    if (match && match[1]) {
      return `https://www.youtube.com/embed/${match[1]}`;
    }
  }
  
  if (url.includes('watch?v=')) {
    url = url.replace('watch?v=', 'embed/').split('&')[0];
  } else if (url.includes('youtu.be/')) {
    url = url.replace('youtu.be/', 'youtube.com/embed/').split('?')[0];
  } else if (url.includes('vimeo.com/') && !url.includes('player.vimeo.com')) {
    const match = url.match(/vimeo\.com\/(\d+)/);
    if (match && match[1]) {
      return `https://player.vimeo.com/video/${match[1]}`;
    }
  }
  return url;
}

const embedUrl = computed(() => getEmbedUrl(selectedPage.value?.video_url))

const pageHeaderMedia = computed(() => {
  const raw = (selectedPage.value?.page_header || '').trim()
  if (!raw) return null

  const lower = raw.toLowerCase()

  if (
    lower.includes('youtube.com') ||
    lower.includes('youtu.be') ||
    lower.includes('drive.google.com') ||
    lower.includes('vimeo.com') ||
    lower.includes('<iframe')
  ) {
    const embed = getEmbedUrl(raw)
    if (embed) {
      return { type: 'video', url: embed }
    }
  }

  if (
    lower.endsWith('.mp4') ||
    lower.endsWith('.webm') ||
    lower.endsWith('.mov') ||
    lower.endsWith('.ogg')
  ) {
    return { type: 'html5-video', url: raw }
  }

  return { type: 'image', url: raw }
})

const isViewLoggedRecently = (pageKey) => {
  try {
    if (typeof window !== 'undefined') {
      const storageKey = `hns_view_${pageKey}`
      if (window.sessionStorage && window.sessionStorage.getItem(storageKey)) {
        return true
      }
      if (window.localStorage) {
        const lastTime = window.localStorage.getItem(storageKey)
        if (lastTime && (Date.now() - parseInt(lastTime, 10)) < 24 * 60 * 60 * 1000) {
          return true
        }
      }
    }
  } catch (e) {}
  return false
}

const markViewLogged = (pageKey) => {
  try {
    if (typeof window !== 'undefined') {
      const storageKey = `hns_view_${pageKey}`
      if (window.sessionStorage) {
        window.sessionStorage.setItem(storageKey, '1')
      }
      if (window.localStorage) {
        window.localStorage.setItem(storageKey, Date.now().toString())
      }
    }
  } catch (e) {}
}

const logPageViewActivity = async (page) => {
  if (!page || !page.name) return
  const pageKey = page.title || page.name

  if (isViewLoggedRecently(pageKey)) {
    return
  }
  markViewLogged(pageKey)

  try {
    const sessionToken = getGlobalSessionToken();
    const storedUser = page.user_email || page.login_user?.email || page.login_user?.name || getGlobalUser();
    const webCode = getEffectiveWebCode();
    const logData = await collectLogData()
    const dyn = getDynamicUrlDetails()

    fetch('/api/method/employee_management.api.track_web_page_activity', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        web_page: page.title || page.name,
        event_type: 'View',
        session_token: sessionToken,
        user: dyn.user_email || storedUser,
        web_code: webCode,
        log: logData,
        dynamic: dyn.dynamic,
        user_email: dyn.user_email || null
      })
    })
  } catch (e) {
  }
}

const activeHorizontalIndices = ref({})
const activeVerticalIndices = ref({})
const expandedAttachmentGroups = ref({})

const isImage = (file) => {
  if (file && file.type === 'Image') return true;
  if (!file || !file.attachment) return false;
  const ext = file.attachment.split('.').pop().toLowerCase();
  return ['jpg', 'jpeg', 'png', 'gif', 'svg', 'webp'].includes(ext);
}

const getDisplayLimit = () => {
  if (selectedPage.value?.display_attachment > 0) return selectedPage.value.display_attachment;
  return selectedPage.value?.attachment_across_page || 2;
}

const getVisibleCount = (groupTitle) => {
  if (expandedAttachmentGroups.value[groupTitle] !== undefined) {
    return expandedAttachmentGroups.value[groupTitle];
  }
  return getDisplayLimit();
}

const showMoreGroups = (groupTitle, total) => {
  const current = getVisibleCount(groupTitle);
  const step = getDisplayLimit();
  expandedAttachmentGroups.value[groupTitle] = Math.min(current + step, total);
}

const showLessGroups = (groupTitle) => {
  const step = getDisplayLimit();
  const current = getVisibleCount(groupTitle);
  expandedAttachmentGroups.value[groupTitle] = Math.max(current - step, step);
}

// Common handler for Show More/Less buttons in dynamic v-html content
const handleHtmlClick = (event) => {
  const btn = event.target.closest('.common-toggle-btn');
  if (btn) {
    const targetId = btn.getAttribute('data-target');
    if (targetId) {
      const content = document.getElementById(targetId);
      if (content) {
        if (content.style.display === "none" || content.style.display === "") {
          content.style.display = "block";
          btn.innerHTML = "Show Less";
        } else {
          content.style.display = "none";
          btn.innerHTML = "Show More";
        }
      }
    }
  }
}

let styleTags = []
let scriptTags = []

const groupedTabs = computed(() => {
  const groups = {}
  const tabs = selectedPage.value?.tabs || []
  
  tabs.forEach(tab => {
    if (!isDisplayed(tab)) return;
    
    const rawGroup = tab.group_name || 'Default Group'
    const groupName = getResolvedGroupName(rawGroup) || 'Default Group'
    if (!groups[groupName]) {
      groups[groupName] = {
        name: groupName,
        rawName: rawGroup,
        horizontal: [],
        vertical: []
      }
    }
    if (tab.tab_type === 'Vertical') {
      groups[groupName].vertical.push(tab)
    } else {
      groups[groupName].horizontal.push(tab)
    }
  })

  const groupList = Object.values(groups).filter(g => g.horizontal.length > 0 || g.vertical.length > 0)

  groupList.forEach(g => {
    g.horizontal = sortChildItems(g.horizontal)
    g.vertical = sortChildItems(g.vertical)
  })

  groupList.sort((a, b) => {
    const orderA = getGroupSortOrder(a.name, a.rawName, 'Tab')
    const orderB = getGroupSortOrder(b.name, b.rawName, 'Tab')
    const hasA = orderA !== null && orderA > 0
    const hasB = orderB !== null && orderB > 0
    if (hasA && hasB) {
      if (orderA !== orderB) return orderA - orderB
    }
    if (hasA && !hasB) return -1
    if (!hasA && hasB) return 1
    return 0
  })
  
  return groupList
})

const verticalTabListRefs = {}
const horizontalTabListRefs = {}
const verticalTabMaxHeights = ref({})
let verticalTabResizeObserver = null
let verticalTabHeightRaf = null

const isTabScrollBarEnabled = computed(() => {
  const val = selectedPage.value?.in_tab_scroll_bar
  return val === 1 || val === '1' || val === true
})

const tabDisplayCount = computed(() => {
  const raw = Number(selectedPage.value?.tab_display_count)
  return Number.isFinite(raw) && raw > 0 ? Math.floor(raw) : 5
})

const shouldShowVerticalTabScroll = (group) => {
  return isTabScrollBarEnabled.value && (group?.vertical?.length || 0) > tabDisplayCount.value
}

const shouldShowHorizontalTabScroll = (group) => {
  return isTabScrollBarEnabled.value && (group?.horizontal?.length || 0) > tabDisplayCount.value
}

const getVerticalTabListStyle = (group) => {
  if (!shouldShowVerticalTabScroll(group)) return {}
  const measuredHeight = verticalTabMaxHeights.value[group.name]
  const fallbackHeight = tabDisplayCount.value * 56
  return {
    maxHeight: `${measuredHeight || fallbackHeight}px`
  }
}

const getHorizontalTabListStyle = (group) => {
  if (!shouldShowHorizontalTabScroll(group)) return {}
  return {
    '--tab-display-count': tabDisplayCount.value
  }
}

const updateVerticalTabMaxHeights = () => {
  if (!isTabScrollBarEnabled.value) {
    if (Object.keys(verticalTabMaxHeights.value).length > 0) {
      verticalTabMaxHeights.value = {}
    }
    return
  }

  const limit = tabDisplayCount.value
  const nextHeights = {}

  Object.entries(verticalTabListRefs).forEach(([groupName, el]) => {
    if (!el) return
    const buttons = el.querySelectorAll(':scope > .sidebar-nav-link')
    if (buttons.length <= limit) return

    let totalHeight = 0
    for (let i = 0; i < limit; i++) {
      totalHeight += buttons[i].getBoundingClientRect().height
    }
    if (totalHeight > 0) {
      nextHeights[groupName] = Math.round(totalHeight)
    }
  })

  const current = verticalTabMaxHeights.value
  const currentKeys = Object.keys(current)
  const nextKeys = Object.keys(nextHeights)
  const isUnchanged =
    currentKeys.length === nextKeys.length &&
    nextKeys.every((key) => current[key] === nextHeights[key])

  if (!isUnchanged) {
    verticalTabMaxHeights.value = nextHeights
  }
}

const scheduleVerticalTabHeightUpdate = () => {
  nextTick(() => {
    if (verticalTabHeightRaf) {
      cancelAnimationFrame(verticalTabHeightRaf)
    }
    verticalTabHeightRaf = requestAnimationFrame(() => {
      verticalTabHeightRaf = null
      updateVerticalTabMaxHeights()
    })
  })
}

const setVerticalTabListRef = (groupName, el) => {
  const prevEl = verticalTabListRefs[groupName]
  if (prevEl === el) return

  if (prevEl && verticalTabResizeObserver) {
    verticalTabResizeObserver.unobserve(prevEl)
  }

  if (el) {
    verticalTabListRefs[groupName] = el
    if (typeof ResizeObserver !== 'undefined') {
      if (!verticalTabResizeObserver) {
        verticalTabResizeObserver = new ResizeObserver(() => {
          scheduleVerticalTabHeightUpdate()
        })
      }
      verticalTabResizeObserver.observe(el)
    }
    scheduleVerticalTabHeightUpdate()
  } else {
    delete verticalTabListRefs[groupName]
  }
}

const setHorizontalTabListRef = (groupName, el) => {
  if (el) {
    horizontalTabListRefs[groupName] = el
  } else {
    delete horizontalTabListRefs[groupName]
  }
}

const scrollTabContainerToActive = (tabType, groupName, idx) => {
  if (!isTabScrollBarEnabled.value) return
  nextTick(() => {
    if (tabType === 'vertical') {
      const container = verticalTabListRefs[groupName]
      if (!container) return
      const activeBtn = container.querySelectorAll(':scope > .sidebar-nav-link')[idx]
      if (!activeBtn) return
      const btnRect = activeBtn.getBoundingClientRect()
      const containerRect = container.getBoundingClientRect()
      if (btnRect.top < containerRect.top) {
        container.scrollBy({ top: btnRect.top - containerRect.top, behavior: 'smooth' })
      } else if (btnRect.bottom > containerRect.bottom) {
        container.scrollBy({ top: btnRect.bottom - containerRect.bottom, behavior: 'smooth' })
      }
    } else if (tabType === 'horizontal') {
      const container = horizontalTabListRefs[groupName]
      if (!container) return
      const activeBtn = container.querySelectorAll(':scope > .section-nav-link')[idx]
      if (!activeBtn) return
      const btnRect = activeBtn.getBoundingClientRect()
      const containerRect = container.getBoundingClientRect()
      if (btnRect.left < containerRect.left) {
        container.scrollBy({ left: btnRect.left - containerRect.left, behavior: 'smooth' })
      } else if (btnRect.right > containerRect.right) {
        container.scrollBy({ left: btnRect.right - containerRect.right, behavior: 'smooth' })
      }
    }
  })
}

watch([groupedTabs, isTabScrollBarEnabled, tabDisplayCount], () => {
  scheduleVerticalTabHeightUpdate()
}, { immediate: true })


const topStickyBannerRef = ref(null)
const topStickyBannerHeight = ref(0)
let bannerResizeObserver = null

const updateBannerHeight = () => {
  if (topStickyBannerRef.value) {
    topStickyBannerHeight.value = topStickyBannerRef.value.offsetHeight || 0
  } else {
    topStickyBannerHeight.value = 0
  }
}

watch(topStickyBannerRef, (el) => {
  if (bannerResizeObserver) {
    bannerResizeObserver.disconnect()
    bannerResizeObserver = null
  }
  if (el) {
    updateBannerHeight()
    if (typeof ResizeObserver !== 'undefined') {
      bannerResizeObserver = new ResizeObserver(() => {
        updateBannerHeight()
      })
      bannerResizeObserver.observe(el)
    }
  } else {
    topStickyBannerHeight.value = 0
  }
})

const sidebarNavRef = ref(null)
const sidebarListRef = ref(null)
const activeNavId = ref('')
const isMobileDrawerOpen = ref(false)
const isSidebarHidden = ref(false)
const handleHideSidebar = () => {
  if (isMobileDrawerOpen.value || (typeof window !== 'undefined' && window.innerWidth <= 768)) {
    isMobileDrawerOpen.value = false
  } else {
    isSidebarHidden.value = true
  }
}

const handleToggleOpen = () => {
  if (typeof window !== 'undefined' && window.innerWidth <= 768) {
    isMobileDrawerOpen.value = true
  } else {
    isSidebarHidden.value = false
  }
}

const effectiveLoginUser = computed(() => {
  const pageUser = selectedPage.value?.login_user;
  const globalData = getGlobalUserData();
  const globalUser = getGlobalUser();
  const contact = getFeedbackContact();

  const userObj = pageUser || globalData || (globalUser ? { user_name: globalUser } : null);
  if (!userObj) return null;

  const result = { ...userObj };
  if (!result.email) {
    if (result.user_name && result.user_name.includes('@')) {
      result.email = result.user_name.trim();
    } else if (globalData?.email && globalData.email.includes('@')) {
      result.email = globalData.email.trim();
    } else if (globalUser && globalUser.includes('@')) {
      result.email = globalUser.trim();
    } else if (contact?.email && contact.email.includes('@')) {
      result.email = contact.email.trim();
    }
  }
  return result;
});

const hasActiveSession = computed(() => {
  if (!isAuthorized.value || isDeactivated.value) return false
  const token = getGlobalSessionToken()
  const user = getGlobalUser()
  const userData = getGlobalUserData()
  return Boolean(
    selectedPage.value?.login_user ||
    (token && (user || userData))
  )
})

const loggedInUserDisplayText = computed(() => {
  if (selectedPage.value?.login_user) {
    return selectedPage.value.login_user.user_name || selectedPage.value.login_user.email || 'User'
  }
  const globalUserData = getGlobalUserData()
  if (globalUserData && (globalUserData.user_name || globalUserData.email)) {
    return globalUserData.user_name || globalUserData.email
  }
  const globalUser = getGlobalUser()
  if (globalUser) {
    return globalUser
  }
  return 'User'
})
const navSearchQuery = ref('')
const collapsedGroups = ref(new Set())
let isClickScrolling = false
let clickScrollTimeout = null

const getSafeId = (str) => {
  if (!str) return 'item'
  return String(str)
    .toLowerCase()
    .replace(/[^a-z0-9_-]+/g, '-')
    .replace(/^-+|-+$/g, '') || 'item'
}

const getSecItemId = (sec, idx) => {
  const code = sec.section_code || sec.name || `sec-${idx}`
  return getSafeId(code)
}

const isGroupCollapsed = (groupId) => {
  return collapsedGroups.value.has(groupId)
}

const toggleGroupCollapse = (groupId) => {
  if (collapsedGroups.value.has(groupId)) {
    collapsedGroups.value.delete(groupId)
  } else {
    collapsedGroups.value.add(groupId)
  }
  collapsedGroups.value = new Set(collapsedGroups.value)
}

const isAllExpanded = computed(() => navMenuItems.value.length > 0 && collapsedGroups.value.size === 0)

const toggleExpandAll = () => {
  if (isAllExpanded.value) {
    navMenuItems.value.forEach(p => {
      collapsedGroups.value.add(p.id)
    })
  } else {
    collapsedGroups.value.clear()
  }
  collapsedGroups.value = new Set(collapsedGroups.value)
}

const isParentActive = (parent) => {
  if (activeNavId.value === parent.id) return true
  if (!parent.children || parent.children.length === 0) return false
  return parent.children.some(c => c.id === activeNavId.value)
}

const navMenuItems = computed(() => {
  const items = []

  const categories = [
    {
      type: 'section',
      order: Number(selectedPage.value?.section_sort_order ?? 1)
    },
    {
      type: 'tab',
      order: Number(selectedPage.value?.tab_sort_order ?? 2)
    },
    {
      type: 'attachment',
      order: Number(selectedPage.value?.attachment_sort_order ?? 3)
    }
  ]

  categories.sort((a, b) => a.order - b.order)

  let parentIndex = 1

  categories.forEach(cat => {
    if (cat.type === 'section') {
      const secGroups = groupedSections.value || {}
      Object.keys(secGroups).forEach(groupName => {
        const secs = secGroups[groupName] || []
        const displayedSecs = secs.filter(s => isDisplayed(s))
        if (displayedSecs.length === 0) return

        const parentId = 'sec-group-' + getSafeId(groupName)
        const parentNum = `${parentIndex}`

        const children = displayedSecs.map((sec, cIdx) => {
          const childId = 'sec-item-' + getSecItemId(sec, cIdx)
          const childNum = `${parentNum}.${cIdx + 1}`
          const childTitle = sec.page_title || sec.section_code || sec.name || `Section ${cIdx + 1}`
          return {
            id: childId,
            num: childNum,
            title: childTitle,
            type: 'section-item',
            parentId,
            data: sec
          }
        })

        const parentTitle = groupName !== 'Default Group' ? groupName : (children[0]?.title || 'Sections')

        items.push({
          id: parentId,
          num: parentNum,
          title: parentTitle,
          type: 'section-group',
          children
        })

        parentIndex++
      })
    } else if (cat.type === 'tab') {
      const tabGroups = groupedTabs.value || []
      tabGroups.forEach(group => {
        const tabSecs = getTabSections(group.name, group.rawName)
        const hasHorizontal = group.horizontal && group.horizontal.length > 0
        const hasVertical = group.vertical && group.vertical.length > 0
        if (!hasHorizontal && !hasVertical && tabSecs.length === 0) return

        const parentId = 'tab-group-' + getSafeId(group.name)
        const parentNum = `${parentIndex}`
        const children = []
        let childIdx = 1

        tabSecs.forEach((sec, idx) => {
          const childId = 'sec-item-' + getSecItemId(sec, idx)
          children.push({
            id: childId,
            num: `${parentNum}.${childIdx++}`,
            title: sec.page_title || sec.section_code || sec.name || `Section ${idx + 1}`,
            type: 'section-item',
            parentId,
            data: sec
          })
        })

        if (hasHorizontal) {
          group.horizontal.forEach((sec, idx) => {
            const childId = `tab-item-${getSafeId(group.name)}-h-${idx}`
            children.push({
              id: childId,
              targetElId: parentId,
              tabType: 'horizontal',
              groupName: group.name,
              tabIndex: idx,
              num: `${parentNum}.${childIdx++}`,
              title: sec.page_title || `Tab ${childIdx}`,
              type: 'tab-item',
              parentId,
              data: sec
            })
          })
        }

        if (hasVertical) {
          group.vertical.forEach((sec, idx) => {
            const childId = `tab-item-${getSafeId(group.name)}-v-${idx}`
            children.push({
              id: childId,
              targetElId: parentId,
              tabType: 'vertical',
              groupName: group.name,
              tabIndex: idx,
              num: `${parentNum}.${childIdx++}`,
              title: sec.page_title || `Tab ${childIdx}`,
              type: 'tab-item',
              parentId,
              data: sec
            })
          })
        }

        const parentTitle = group.name !== 'Default Group' ? group.name : (children[0]?.title || 'Tabs')

        items.push({
          id: parentId,
          num: parentNum,
          title: parentTitle,
          type: 'tab-group',
          children
        })

        parentIndex++
      })
    } else if (cat.type === 'attachment') {
      const attGroups = groupedAttachments.value || {}
      Object.keys(attGroups).forEach(groupTitle => {
        const gData = attGroups[groupTitle]
        const attSecs = getAttachmentSections(groupTitle)
        const hasGeneral = gData.general && gData.general.length > 0
        const subGroupKeys = Object.keys(gData.subGroups || {})
        if (!hasGeneral && subGroupKeys.length === 0 && attSecs.length === 0) return

        const parentId = 'att-group-' + getSafeId(groupTitle)
        const parentNum = `${parentIndex}`
        const children = []
        let childIdx = 1

        attSecs.forEach((sec, idx) => {
          const childId = 'sec-item-' + getSecItemId(sec, idx)
          children.push({
            id: childId,
            num: `${parentNum}.${childIdx++}`,
            title: sec.page_title || sec.section_code || sec.name || `Section ${childIdx - 1}`,
            type: 'section-item',
            parentId,
            data: sec
          })
        })

        if (hasGeneral) {
          children.push({
            id: 'att-general-' + getSafeId(groupTitle),
            num: `${parentNum}.${childIdx++}`,
            title: 'General Files',
            type: 'attachment-general',
            parentId,
            groupTitle
          })
        }

        subGroupKeys.forEach(subTitle => {
          children.push({
            id: 'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle),
            num: `${parentNum}.${childIdx++}`,
            title: subTitle,
            type: 'attachment-subgroup',
            parentId,
            groupTitle,
            subTitle
          })
        })

        const parentTitle = groupTitle !== 'Attachments' && groupTitle !== 'General' ? groupTitle : 'Attachments'

        items.push({
          id: parentId,
          num: parentNum,
          title: parentTitle,
          type: 'attachment-group',
          children
        })

        parentIndex++
      })
    }
  })

  return items
})

const parentNumMap = computed(() => {
  const map = {}
  navMenuItems.value.forEach(p => {
    map[p.id] = p.num
  })
  return map
})

const childNumMap = computed(() => {
  const map = {}
  navMenuItems.value.forEach(p => {
    (p.children || []).forEach(c => {
      map[c.id] = c.num
    })
  })
  return map
})

const getParentNum = (type, groupName) => {
  const id = `${type === 'section' ? 'sec' : type === 'tab' ? 'tab' : 'att'}-group-${getSafeId(groupName)}`
  return parentNumMap.value[id] || ''
}

const getSecChildNum = (sec, groupName, idx) => {
  const id = 'sec-item-' + getSecItemId(sec, idx)
  return childNumMap.value[id] || ''
}

const getTabChildNum = (tabType, groupName, idx) => {
  const parent = navMenuItems.value.find(p => p.id === 'tab-group-' + getSafeId(groupName))
  if (parent && parent.children) {
    const match = parent.children.find(c => c.tabType === tabType && c.tabIndex === idx)
    return match ? match.num : ''
  }
  return ''
}

const getAttChildNum = (groupTitle, subTitle) => {
  const id = 'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle)
  return childNumMap.value[id] || ''
}

const filteredNavMenuItems = computed(() => {
  const query = navSearchQuery.value.trim().toLowerCase()
  if (!query) return navMenuItems.value

  return navMenuItems.value
    .map(parent => {
      const parentMatches = parent.title.toLowerCase().includes(query) || parent.num.includes(query)
      const matchingChildren = (parent.children || []).filter(c => 
        c.title.toLowerCase().includes(query) || c.num.includes(query)
      )

      if (parentMatches || matchingChildren.length > 0) {
        return {
          ...parent,
          children: parentMatches ? parent.children : matchingChildren
        }
      }
      return null
    })
    .filter(Boolean)
})

const totalNavChildrenCount = computed(() => {
  let count = 0
  navMenuItems.value.forEach(p => {
    count += (p.children || []).length
  })
  return count
})

const logAttachmentClickActivity = async (file, groupTitle = '', subTitle = '') => {
  if (!file) return
  try {
    const sessionToken = getGlobalSessionToken()
    const storedUser = selectedPage.value?.user_email || selectedPage.value?.login_user?.email || getGlobalUser()
    const webCode = getEffectiveWebCode()
    const logData = await collectLogData()
    const dyn = getDynamicUrlDetails()

    const sectionVal = groupTitle || file.group_title || ''
    const tabVal = subTitle || file.group_sub_title || ''
    const attachmentVal = file.drive_label || file.pdf_label || file.image_text || file.page_title || (typeof file.attachment === 'string' ? file.attachment.split('/').pop() : '') || file.name || ''

    fetch('/api/method/employee_management.api.track_web_page_activity', {
      method: 'POST',
      keepalive: true,
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        web_page: selectedPage.value?.title || selectedPage.value?.main_title || selectedPage.value?.name || props.pageName || '',
        section: sectionVal || null,
        tab: tabVal || null,
        attachment: attachmentVal || null,
        event_type: 'Click',
        session_token: sessionToken,
        user: dyn.user_email || storedUser,
        web_code: webCode,
        log: logData,
        dynamic: dyn.dynamic,
        user_email: dyn.user_email || null
      })
    }).catch(() => {})
  } catch (err) {}
}

const logSidebarClickActivity = async (item, parent = null) => {
  if (!item) return
  try {
    const sessionToken = getGlobalSessionToken()
    const storedUser = getGlobalUser()
    const webCode = getEffectiveWebCode()
    const logData = await collectLogData()

    let sectionVal = ''
    let tabVal = ''
    let attachmentVal = ''

    if (item.type === 'section-item') {
      sectionVal = item.data?.page_title || item.data?.section_code || item.data?.name || item.title || ''
    } else if (item.type === 'section-group') {
      sectionVal = item.title || ''
    } else if (item.type === 'tab-item') {
      sectionVal = (item.groupName && item.groupName !== 'Default Group') ? item.groupName : (parent?.title || '')
      tabVal = item.data?.page_title || item.title || item.data?.tab_code || item.data?.name || ''
    } else if (item.type === 'tab-group') {
      sectionVal = item.title || ''
    } else if (item.type === 'attachment-general') {
      sectionVal = item.groupTitle || parent?.title || ''
      attachmentVal = item.title || ''
    } else if (item.type === 'attachment-subgroup') {
      sectionVal = item.groupTitle || parent?.title || ''
      tabVal = item.subTitle || item.title || ''
    } else if (item.type === 'attachment-item') {
      sectionVal = item.groupTitle || parent?.title || ''
      attachmentVal = item.title || ''
    } else if (item.type === 'attachment-group') {
      sectionVal = item.title || ''
    } else {
      sectionVal = item.title || ''
    }

    const dyn = getDynamicUrlDetails()
    fetch('/api/method/employee_management.api.track_web_page_activity', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        web_page: selectedPage.value?.title || selectedPage.value?.main_title || selectedPage.value?.name || props.pageName || '',
        section: sectionVal || null,
        tab: tabVal || null,
        attachment: attachmentVal || null,
        event_type: 'Click',
        session_token: sessionToken,
        user: dyn.user_email || storedUser,
        web_code: webCode,
        log: logData,
        dynamic: dyn.dynamic,
        user_email: dyn.user_email || null
      })
    }).catch(() => {})
  } catch (e) {}
}

const scrollToElement = (targetElement, isSmooth = true) => {
  if (!targetElement) return false
  const stickyBanner = document.querySelector('.hns-top-sticky-banner') || document.querySelector('.hns-sticky-page-title-banner')
  const bannerHeight = stickyBanner ? stickyBanner.offsetHeight : 0
  const headerOffset = targetElement.id === 'page-top-sticky-banner' ? 25 : (bannerHeight + 25)
  const elementPosition = targetElement.getBoundingClientRect().top
  const offsetPosition = elementPosition + window.pageYOffset - headerOffset

  isClickScrolling = true
  if (clickScrollTimeout) clearTimeout(clickScrollTimeout)
  clickScrollTimeout = setTimeout(() => {
    isClickScrolling = false
  }, 900)

  window.scrollTo({
    top: Math.max(0, offsetPosition),
    behavior: isSmooth ? 'smooth' : 'auto'
  })
  return true
}



const normalizeTarget = (str) => {
  if (!str) return ''
  return String(str)
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]/g, '')
}

const buildUpdatedUrl = (currentHref, targetCode, pageName) => {
  const code = String(targetCode || '').trim()
  const page = String(pageName || '').trim()
  if (!code) return currentHref

  const existingParams = new URLSearchParams()
  if (typeof window !== 'undefined' && window.location.search) {
    const sp = new URLSearchParams(window.location.search)
    sp.forEach((v, k) => existingParams.set(k, v))
  }

  if (currentHref.includes('?')) {
    const qParts = currentHref.split('?')
    for (let i = 1; i < qParts.length; i++) {
      const q = qParts[i].split('#')[0]
      const sp = new URLSearchParams(q)
      sp.forEach((v, k) => {
        if (!existingParams.has(k)) existingParams.set(k, v)
      })
    }
  }

  const activeCode = getActiveWebCode()
  if (activeCode && !existingParams.has('web_code')) {
    existingParams.set('web_code', activeCode)
  }

  const queryString = existingParams.toString() ? `?${existingParams.toString()}` : ''
  const hashIdx = currentHref.indexOf('#')

  if (hashIdx === -1) {
    const baseBeforeSearch = currentHref.split('?')[0]
    return `${baseBeforeSearch}${queryString}#${code}`
  }

  const baseBeforeHash = currentHref.slice(0, hashIdx).split('?')[0]
  const fullHash = currentHref.slice(hashIdx)
  const hashParts = fullHash.split('#').filter(Boolean)
  const firstPart = hashParts[0] ? hashParts[0].split('?')[0].replace(/^\/+|\/+$/g, '') : ''
  const pageSegment = firstPart || page || 'hr_employee_portal'

  return `${baseBeforeHash}#${pageSegment}#${code}${queryString}`
}

const updateUrlHash = (targetCode) => {
  if (typeof window === 'undefined' || !targetCode) return
  try {
    const pageName = props.pageName || selectedPage.value?.name || selectedPage.value?.title || ''
    const newUrl = buildUpdatedUrl(window.location.href, targetCode, pageName)
    window.history.replaceState(window.history.state, '', newUrl)
  } catch (e) {
    try {
      window.location.hash = targetCode
    } catch (err) {}
  }
}

const getUrlTargetCode = () => {
  if (typeof window === 'undefined') return ''

  const searchParams = new URLSearchParams(window.location.search)
  let val = (
    searchParams.get('section') ||
    searchParams.get('tab') ||
    searchParams.get('attachment') ||
    searchParams.get('target') ||
    searchParams.get('sec')
  )
  if (val) return decodeURIComponent(val).trim()

  const hash = window.location.hash || ''
  if (!hash) return ''

  const rawHash = hash.replace(/^#+/, '')
  const hashSegments = rawHash.split('#')
  let lastSegment = hashSegments[hashSegments.length - 1] || ''
  lastSegment = lastSegment.split('?')[0].replace(/^\/+|\/+$/g, '').trim()

  const curPageName = (props.pageName || selectedPage.value?.name || selectedPage.value?.title || '').toLowerCase()
  if (lastSegment && lastSegment.toLowerCase() !== curPageName) {
    return decodeURIComponent(lastSegment)
  }

  return ''
}

const resolveTarget = (rawTarget) => {
  if (!rawTarget) return null
  const target = String(rawTarget).trim()
  if (!target) return null
  const normTarget = normalizeTarget(target)

  for (const parent of navMenuItems.value) {
    if (
      parent.id === target ||
      normalizeTarget(parent.id) === normTarget ||
      normalizeTarget(parent.title) === normTarget ||
      normalizeTarget(parent.num) === normTarget
    ) {
      return { type: 'parent', item: parent, parent: null }
    }

    if (parent.children && parent.children.length > 0) {
      for (const child of parent.children) {
        const secData = child.data || {}
        const childMatches = [
          child.id,
          secData.section_code,
          secData.tab_code,
          secData.name,
          secData.page_title,
          child.title,
          child.num,
          child.subTitle
        ].filter(Boolean)

        for (const val of childMatches) {
          if (val === target || normalizeTarget(val) === normTarget) {
            return { type: child.type, item: child, parent }
          }
        }
      }
    }
  }

  const rawSections = selectedPage.value?.sections || selectedPage.value?.section || []
  for (let idx = 0; idx < rawSections.length; idx++) {
    const sec = rawSections[idx]
    const candidates = [sec.section_code, sec.name, sec.page_title].filter(Boolean)
    for (const val of candidates) {
      if (val === target || normalizeTarget(val) === normTarget) {
        const secId = 'sec-item-' + getSecItemId(sec, idx)
        for (const parent of navMenuItems.value) {
          const matchChild = (parent.children || []).find(c => 
            c.id === secId || 
            (c.data && (c.data.section_code === sec.section_code || c.data.name === sec.name))
          )
          if (matchChild) {
            return { type: 'section-item', item: matchChild, parent }
          }
        }
        return { type: 'section-direct', id: secId, sec }
      }
    }
  }

  const rawTabs = selectedPage.value?.tabs || []
  for (const tab of rawTabs) {
    const candidates = [tab.tab_code, tab.name, tab.page_title].filter(Boolean)
    for (const val of candidates) {
      if (val === target || normalizeTarget(val) === normTarget) {
        for (const parent of navMenuItems.value) {
          const matchChild = (parent.children || []).find(c =>
            (c.data && (c.data.tab_code === tab.tab_code || c.data.name === tab.name)) ||
            (c.title === tab.page_title)
          )
          if (matchChild) {
            return { type: 'tab-item', item: matchChild, parent }
          }
        }
      }
    }
  }

  const attGroups = groupedAttachments.value || {}
  for (const [groupTitle, gData] of Object.entries(attGroups)) {
    if (normalizeTarget(groupTitle) === normTarget) {
      const parent = navMenuItems.value.find(p => p.id === 'att-group-' + getSafeId(groupTitle))
      return { type: 'parent', item: parent || { id: 'att-group-' + getSafeId(groupTitle) }, parent: null }
    }
    for (const [subTitle, files] of Object.entries(gData.subGroups || {})) {
      if (normalizeTarget(subTitle) === normTarget) {
        const subId = 'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle)
        const parent = navMenuItems.value.find(p => p.id === 'att-group-' + getSafeId(groupTitle))
        const matchChild = parent?.children?.find(c => c.id === subId)
        return { 
          type: 'attachment-subgroup', 
          item: matchChild || { id: subId, groupTitle, subTitle }, 
          parent 
        }
      }
      for (const file of files) {
        const fileCandidates = [
          file.drive_label,
          file.pdf_label,
          file.image_text,
          file.name,
          typeof file.attachment === 'string' ? file.attachment.split('/').pop() : ''
        ].filter(Boolean)
        for (const fc of fileCandidates) {
          if (fc === target || normalizeTarget(fc) === normTarget) {
            const subId = 'att-sub-' + getSafeId(groupTitle) + '-' + getSafeId(subTitle)
            const parent = navMenuItems.value.find(p => p.id === 'att-group-' + getSafeId(groupTitle))
            return {
              type: 'attachment-subgroup',
              item: { id: subId, groupTitle, subTitle, file },
              parent
            }
          }
        }
      }
    }
  }

  if (typeof document !== 'undefined') {
    const directEl = (
      document.getElementById(target) ||
      document.getElementById('sec-item-' + getSafeId(target)) ||
      document.getElementById('sec-group-' + getSafeId(target)) ||
      document.getElementById('tab-group-' + getSafeId(target)) ||
      document.getElementById('att-group-' + getSafeId(target)) ||
      document.querySelector(`[data-section-code="${target}"]`)
    )
    if (directEl && directEl.id) {
      return { type: 'element-direct', id: directEl.id }
    }
  }

  return null
}

const getTargetElement = (resolved) => {
  if (!resolved) return null
  if (resolved.type === 'tab-item') {
    const elId = resolved.item?.targetElId || resolved.parent?.id || resolved.item?.parentId
    return elId ? document.getElementById(elId) : null
  }
  if (resolved.item?.id) {
    const el = document.getElementById(resolved.item.id)
    if (el) return el
  }
  if (resolved.id) {
    const el = document.getElementById(resolved.id)
    if (el) return el
  }
  if (resolved.parent?.id) {
    const el = document.getElementById(resolved.parent.id)
    if (el) return el
  }
  return null
}

const scrollToResolvedTarget = (resolved, isSmooth = true) => {
  if (!resolved) return false

  if (resolved.type === 'tab-item') {
    if (resolved.item.tabType === 'horizontal') {
      activeHorizontalIndices.value[resolved.item.groupName] = resolved.item.tabIndex
      scrollTabContainerToActive('horizontal', resolved.item.groupName, resolved.item.tabIndex)
    } else if (resolved.item.tabType === 'vertical') {
      activeVerticalIndices.value[resolved.item.groupName] = resolved.item.tabIndex
      scrollTabContainerToActive('vertical', resolved.item.groupName, resolved.item.tabIndex)
    }
    activeNavId.value = resolved.item.id
    if (resolved.parent && isGroupCollapsed(resolved.parent.id)) {
      collapsedGroups.value.delete(resolved.parent.id)
      collapsedGroups.value = new Set(collapsedGroups.value)
    }
    scrollSidebarToActiveItem(resolved.item.id, true)

    nextTick(() => {
      const elId = resolved.item.targetElId || resolved.parent?.id || resolved.item.parentId || resolved.item.id
      const targetElement = document.getElementById(elId)
      if (targetElement) {
        scrollToElement(targetElement, isSmooth)
      }
      setTimeout(() => {
        scrollSidebarToActiveItem(resolved.item.id, true)
      }, 150)
    })
    return true
  }

  if (resolved.type === 'section-item') {
    activeNavId.value = resolved.item.id
    if (resolved.parent && isGroupCollapsed(resolved.parent.id)) {
      collapsedGroups.value.delete(resolved.parent.id)
      collapsedGroups.value = new Set(collapsedGroups.value)
    }
    scrollSidebarToActiveItem(resolved.item.id, true)

    nextTick(() => {
      const targetElement = document.getElementById(resolved.item.id)
      if (targetElement) {
        scrollToElement(targetElement, isSmooth)
      }
      setTimeout(() => {
        scrollSidebarToActiveItem(resolved.item.id, true)
      }, 150)
    })
    return true
  }

  if (resolved.type === 'attachment-subgroup' || resolved.type === 'attachment-item') {
    const groupTitle = resolved.item.groupTitle
    if (groupTitle && groupedAttachments.value[groupTitle]?.subGroups) {
      const total = Object.keys(groupedAttachments.value[groupTitle].subGroups).length
      expandedAttachmentGroups.value[groupTitle] = total
    }
    activeNavId.value = resolved.item.id
    if (resolved.parent && isGroupCollapsed(resolved.parent.id)) {
      collapsedGroups.value.delete(resolved.parent.id)
      collapsedGroups.value = new Set(collapsedGroups.value)
    }
    scrollSidebarToActiveItem(resolved.item.id, true)

    nextTick(() => {
      const targetElement = document.getElementById(resolved.item.id) || (resolved.parent?.id ? document.getElementById(resolved.parent.id) : null)
      if (targetElement) {
        scrollToElement(targetElement, isSmooth)
      }
      setTimeout(() => {
        scrollSidebarToActiveItem(resolved.item.id, true)
      }, 150)
    })
    return true
  }

  if (resolved.type === 'parent') {
    if (isGroupCollapsed(resolved.item.id)) {
      collapsedGroups.value.delete(resolved.item.id)
      collapsedGroups.value = new Set(collapsedGroups.value)
    }
    activeNavId.value = resolved.item.children?.[0]?.id || resolved.item.id
    scrollSidebarToActiveItem(activeNavId.value, true)

    nextTick(() => {
      const targetElement = document.getElementById(resolved.item.id)
      if (targetElement) {
        scrollToElement(targetElement, isSmooth)
      }
      setTimeout(() => {
        scrollSidebarToActiveItem(activeNavId.value, true)
      }, 150)
    })
    return true
  }

  if (resolved.type === 'element-direct' || resolved.type === 'section-direct') {
    const elId = resolved.id
    nextTick(() => {
      const targetElement = document.getElementById(elId)
      if (targetElement) {
        scrollToElement(targetElement, isSmooth)
      }
    })
    return true
  }

  return false
}

const navigateToUrlTarget = (isSmooth = true, retryCount = 0) => {
  const targetCode = getUrlTargetCode()
  if (!targetCode) return

  nextTick(() => {
    const resolved = resolveTarget(targetCode)
    if (resolved) {
      const el = getTargetElement(resolved)
      if (el) {
        scrollToResolvedTarget(resolved, isSmooth)
        return
      }
    }

    if (retryCount < 8) {
      setTimeout(() => {
        navigateToUrlTarget(isSmooth, retryCount + 1)
      }, 150 * (retryCount + 1))
    }
  })
}

const selectTab = (tabType, groupName, idx) => {
  if (tabType === 'horizontal') {
    activeHorizontalIndices.value[groupName] = idx
  } else {
    activeVerticalIndices.value[groupName] = idx
  }
  scrollTabContainerToActive(tabType, groupName, idx)
  const childId = `tab-item-${getSafeId(groupName)}-${tabType === 'horizontal' ? 'h' : 'v'}-${idx}`
  activeNavId.value = childId
  const parentId = 'tab-group-' + getSafeId(groupName)
  if (isGroupCollapsed(parentId)) {
    collapsedGroups.value.delete(parentId)
    collapsedGroups.value = new Set(collapsedGroups.value)
  }
  scrollSidebarToActiveItem(childId, true)

  try {
    const list = tabType === 'horizontal' ? groupedTabs.value.find(g => g.name === groupName)?.horizontal : groupedTabs.value.find(g => g.name === groupName)?.vertical
    const tabItem = list ? list[idx] : null
    const tabCode = tabItem?.tab_code || tabItem?.name
    if (tabCode) {
      updateUrlHash(tabCode)
    }
    logSidebarClickActivity({
      title: tabItem?.page_title || tabItem?.name || `Tab ${idx + 1}`,
      type: 'tab-item',
      groupName: groupName,
      data: tabItem
    })
  } catch (e) {}
}

const handleParentRowClick = (parent) => {
  if (parent.children && parent.children.length > 0) {
    toggleGroupCollapse(parent.id)
  }
  handleNavClick(parent)
}

const handleNavClick = (item, parent = null) => {
  logSidebarClickActivity(item, parent)
  let targetId = item.id

  if (item.type === 'tab-group') {
    const activeTabIdx = activeHorizontalIndices.value[item.title] ?? 0
    const activeChild = (item.children || []).find(c => c.tabIndex === activeTabIdx) || item.children?.[0]
    activeNavId.value = activeChild ? activeChild.id : item.id
    targetId = item.id
  } else if (item.type === 'section-group' || item.type === 'attachment-group') {
    activeNavId.value = item.children?.[0]?.id || item.id
    targetId = item.id
  } else if (item.type === 'tab-item') {
    activeNavId.value = item.id
    if (item.tabType === 'horizontal') {
      activeHorizontalIndices.value[item.groupName] = item.tabIndex
      scrollTabContainerToActive('horizontal', item.groupName, item.tabIndex)
    } else if (item.tabType === 'vertical') {
      activeVerticalIndices.value[item.groupName] = item.tabIndex
      scrollTabContainerToActive('vertical', item.groupName, item.tabIndex)
    }
    targetId = item.targetElId || item.parentId || item.id
  } else {
    activeNavId.value = item.id
    if (item.type === 'attachment-subgroup' && item.groupTitle) {
      const totalSubGroups = Object.keys(groupedAttachments.value[item.groupTitle]?.subGroups || {}).length
      expandedAttachmentGroups.value[item.groupTitle] = totalSubGroups
    }
    targetId = item.id
  }

  const targetCode = item.data?.section_code || item.data?.tab_code || item.id
  if (targetCode) {
    updateUrlHash(targetCode)
  }

  isClickScrolling = true
  if (clickScrollTimeout) clearTimeout(clickScrollTimeout)
  clickScrollTimeout = setTimeout(() => {
    isClickScrolling = false
  }, 900)

  nextTick(() => {
    let targetElement = document.getElementById(targetId)
    if (!targetElement && (item.type === 'section-group' || item.type === 'tab-group' || item.type === 'attachment-group')) {
      targetElement = document.getElementById('page-top-sticky-banner') || document.getElementById('page-top-title-banner')
    }
    if (targetElement) {
      scrollToElement(targetElement, true)
    }
  })

  if (parent && isGroupCollapsed(parent.id)) {
    collapsedGroups.value.delete(parent.id)
    collapsedGroups.value = new Set(collapsedGroups.value)
  }

  if (!item.children || item.children.length === 0) {
    isMobileDrawerOpen.value = false
  }
}

const scrollSidebarToActiveItem = (targetId, force = false) => {
  if (!sidebarListRef.value) return
  if (isClickScrolling && !force) return
  nextTick(() => {
    const listEl = sidebarListRef.value
    if (!listEl) return
    const activeBtn = listEl.querySelector(`[data-nav-id="${targetId}"]`)
    if (activeBtn) {
      const activeRect = activeBtn.getBoundingClientRect()
      const listRect = listEl.getBoundingClientRect()

      if (activeRect.top < listRect.top + 30) {
        listEl.scrollBy({ top: activeRect.top - listRect.top - 30, behavior: 'smooth' })
      } else if (activeRect.bottom > listRect.bottom - 30) {
        listEl.scrollBy({ top: activeRect.bottom - listRect.bottom + 30, behavior: 'smooth' })
      }
    }
  })
}

let ticking = false
const handleWindowScroll = () => {
  if (isClickScrolling) return

  const allNavElements = []
  navMenuItems.value.forEach(parent => {
    const pEl = document.getElementById(parent.id)
    if (pEl) {
      allNavElements.push({ id: parent.id, el: pEl, isParent: true, parent })
    }
    (parent.children || []).forEach(child => {
      if (child.id !== parent.id) {
        const cEl = document.getElementById(child.id)
        if (cEl) {
          allNavElements.push({ id: child.id, el: cEl, isParent: false, parent, child })
        }
      }
    })
  })

  if (allNavElements.length === 0) return

  allNavElements.sort((a, b) => {
    const topA = a.el.getBoundingClientRect().top + window.pageYOffset
    const topB = b.el.getBoundingClientRect().top + window.pageYOffset
    return topA - topB
  })

  const viewportThreshold = 220
  let currentActiveItem = null

  for (let i = 0; i < allNavElements.length; i++) {
    const item = allNavElements[i]
    const rect = item.el.getBoundingClientRect()
    if (rect.top <= viewportThreshold) {
      currentActiveItem = item
    } else {
      break
    }
  }

  if (currentActiveItem) {
    let resolvedId = currentActiveItem.id

    if (currentActiveItem.isParent && currentActiveItem.parent?.type === 'tab-group') {
      const currentChild = (currentActiveItem.parent.children || []).find(c => c.id === activeNavId.value)
      if (currentChild) {
        resolvedId = currentChild.id
      } else {
        const vIdx = activeVerticalIndices.value[currentActiveItem.parent.title]
        const hIdx = activeHorizontalIndices.value[currentActiveItem.parent.title]
        const targetIdx = (vIdx !== undefined && vIdx >= 0) ? vIdx : ((hIdx !== undefined && hIdx >= 0) ? hIdx : 0)
        const activeChild = (currentActiveItem.parent.children || []).find(c => c.tabIndex === targetIdx) || currentActiveItem.parent.children?.[0]
        if (activeChild) {
          resolvedId = activeChild.id
        }
      }
    } else if (currentActiveItem.isParent && currentActiveItem.parent?.children?.length > 0) {
      const currentChild = (currentActiveItem.parent.children || []).find(c => c.id === activeNavId.value)
      if (currentChild) {
        resolvedId = currentChild.id
      } else {
        resolvedId = currentActiveItem.parent.children[0]?.id || currentActiveItem.id
      }
    }

    if (resolvedId && resolvedId !== activeNavId.value) {
      activeNavId.value = resolvedId
      scrollSidebarToActiveItem(resolvedId)
    }
  }
}

const onScrollThrottled = () => {
  if (!ticking) {
    window.requestAnimationFrame(() => {
      handleWindowScroll()
      ticking = false
    })
    ticking = true
  }
}

watch(navMenuItems, (items) => {
  if (items && items.length > 0) {
    const allParentIds = items.map(p => p.id)
    collapsedGroups.value = new Set(allParentIds)

    const targetCode = getUrlTargetCode()
    if (targetCode) {
      const resolved = resolveTarget(targetCode)
      if (resolved?.parent?.id) {
        collapsedGroups.value.delete(resolved.parent.id)
        collapsedGroups.value = new Set(collapsedGroups.value)
      }
      if (resolved?.item?.id) {
        activeNavId.value = resolved.item.id
      }
      navigateToUrlTarget(false)
    } else if (!activeNavId.value) {
      const first = items[0]
      if (first.children && first.children.length > 0) {
        activeNavId.value = first.children[0].id
      } else {
        activeNavId.value = first.id
      }
    }
  }
}, { immediate: true })

watch(selectedPage, (newVal) => {
  if (newVal && newVal.name && newVal.is_authorized !== false && !newVal.is_deactivated) {
    logPageViewActivity(newVal)
  }
}, { immediate: true })

watch(groupedTabs, (groups) => {
  groups.forEach(g => {
    if (activeHorizontalIndices.value[g.name] === undefined) {
      activeHorizontalIndices.value[g.name] = 0
    }
    if (activeVerticalIndices.value[g.name] === undefined) {
      activeVerticalIndices.value[g.name] = 0
    }
  })
}, { immediate: true })

const activeSections = computed(() => {
  const sections = []
  groupedTabs.value.forEach(g => {
    const hIdx = activeHorizontalIndices.value[g.name] || 0
    if (g.horizontal[hIdx] && isDisplayed(g.horizontal[hIdx])) sections.push(g.horizontal[hIdx])
    
    const vIdx = activeVerticalIndices.value[g.name] || 0
    if (g.vertical[vIdx] && isDisplayed(g.vertical[vIdx])) sections.push(g.vertical[vIdx])
  })
  
  const rawSections = selectedPage.value?.sections || selectedPage.value?.section
  if (rawSections && Array.isArray(rawSections)) {
    rawSections.forEach(sec => {
      if (isDisplayed(sec)) sections.push(sec)
    })
  }
  
  return sections
})

const fetchPriceList = async (webCode, pwd = '') => {
  if (!webCode) return;
  try {
    const payload = {
      web_code: webCode,
    };
    const sessionToken = getGlobalSessionToken();
    if (sessionToken) {
      payload.session_token = sessionToken;
    }
    if (pwd) {
      payload.password = pwd;
    }
    const pRes = await fetch('/api/method/employee_management.api.get_web_price_list', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
      body: JSON.stringify(payload),
    });
    if (pRes.ok) {
      const pData = await pRes.json();
      const msg = pData.message || {};
      if (msg && (!msg._is_protected || msg._is_authorized)) {
        priceListMap.value = { ...priceListMap.value, ...msg };
      }
    }
  } catch (e) {
    console.error("Failed to fetch price list", e);
  }
}

const saveCachedPage = (key, val) => {
  try { localStorage.setItem(key, val); } catch (e) {}
}

const removeCachedPage = (key) => {
  try { localStorage.removeItem(key); } catch (e) {}
}

const processLoadedPage = (msg, cacheKey) => {
  try {
    if (!msg) return;
    if (msg.section && !msg.sections) {
      msg.sections = msg.section;
    }
    if (msg.sections && Array.isArray(msg.sections)) {
      msg.sections.forEach(s => {
        if (s && s.content && typeof s.content === 'string') {
          s.content = decodeHtml(s.content);
        }
      });
    }
    if (msg.tabs && Array.isArray(msg.tabs)) {
      msg.tabs.forEach(t => {
        if (t && t.content && typeof t.content === 'string') {
          t.content = decodeHtml(t.content);
        }
      });
    }
    if (cacheKey) {
      saveCachedPage(cacheKey, JSON.stringify(msg));
    }
  } catch (e) {
    console.warn("processLoadedPage non-critical error:", e);
  }
}

const getPageCacheKey = (name, webCode) => {
  return webCode ? `hns_page_${name}_${webCode}` : `hns_page_${name}`;
}

const handlePageResponse = (pageMsg, name, webCode) => {
  const resolvedWebCode = pageMsg?.enforced_web_code || pageMsg?.web_code || webCode;
  const cacheKey = getPageCacheKey(name, resolvedWebCode);
  if (pageMsg) {
    if (pageMsg.section && !pageMsg.sections) {
      pageMsg.sections = pageMsg.section;
    }
  }

  if (pageMsg && pageMsg.is_deactivated) {
    isDeactivated.value = true;
    isProtected.value = false;
    isAuthorized.value = false;
    selectedPage.value = pageMsg;
    removeCachedPage(cacheKey);
    return;
  }
  isDeactivated.value = false;

  if (pageMsg && pageMsg.is_protected && !pageMsg.is_authorized) {
    isProtected.value = true;
    isAuthorized.value = false;
    selectedPage.value = pageMsg;
    removeCachedPage(cacheKey);
    if (pageMsg.error || pageMsg.session_expired) {
      clearGlobalSession();
    }
    return;
  }

  isProtected.value = !!(pageMsg && pageMsg.is_protected);
  isAuthorized.value = true;
  selectedPage.value = pageMsg;
  if (pageMsg && pageMsg.dynamic_password) {
    removeCachedPage(cacheKey);
  }

  if (pageMsg && pageMsg.session_token && pageMsg.is_authorized) {
    const userToSave = pageMsg.login_user || getGlobalUserData() || getGlobalUser();
    if (userToSave) {
      setGlobalSession(pageMsg.session_token, userToSave);
    }
  }

  if (pageMsg && pageMsg.enforced_web_code) {
    ensureWebCodeInUrl(pageMsg.enforced_web_code);
    setStoredWebCode(pageMsg.enforced_web_code, name);
  }

  if (pageMsg && pageMsg.price_list && Object.keys(pageMsg.price_list).length > 0) {
    priceListMap.value = pageMsg.price_list;
  }

  if (pageMsg && Object.keys(pageMsg).length > 0 && ((pageMsg.tabs && pageMsg.tabs.length > 0) || pageMsg.content || pageMsg.sections)) {
    processLoadedPage(pageMsg, cacheKey);
    if (webCode && (!pageMsg.price_list || Object.keys(pageMsg.price_list).length === 0)) {
      fetchPriceList(webCode);
    }
  } else if (pageMsg && Object.keys(pageMsg).length > 0) {
    processLoadedPage(pageMsg, cacheKey);
    if (webCode && (!pageMsg.price_list || Object.keys(pageMsg.price_list).length === 0)) {
      fetchPriceList(webCode);
    }
  } else {
    error.value = `No content found in the '${name}' Custom Web Page.`;
    removeStoredCredential(cacheKey);
  }
}

const fetchPageData = async (name, forceRefresh = false) => {
  if (!name) return;
  const webCode = getEffectiveWebCode();
  const dynamicPw = extractDynamicPasswordFromUrl();
  const cacheKey = getPageCacheKey(name, webCode);
  const sessionToken = getGlobalSessionToken();
  const cachedContent = (forceRefresh || dynamicPw || (sessionToken && !webCode)) ? '' : (localStorage.getItem(cacheKey) || '');

  error.value = null;
  passwordError.value = '';
  isDeactivated.value = false;
  isProtected.value = false;
  isAuthorized.value = true;

  const storedUser = getGlobalUser() || getFeedbackContact()?.email || '';
  if (storedUser && !enteredUsername.value) {
    enteredUsername.value = storedUser;
  }
  if (!forceRefresh && props.initialPageData && (props.initialPageData.name === name || props.initialPageData.route === name)) {
    if (props.initialPageData.is_protected && !props.initialPageData.is_authorized && sessionToken) {
      // Session token exists to verify against server
    } else {
      handlePageResponse(props.initialPageData, name, webCode);
      loading.value = false;
      return;
    }
  }

  if (cachedContent) {
    try {
      const parsed = JSON.parse(cachedContent);
      if (!webCode && (parsed?.employee_name || parsed?.customer_name || parsed?.web_code)) {
        removeCachedPage(cacheKey);
      } else {
        selectedPage.value = parsed;
        if (selectedPage.value?.price_list) {
          priceListMap.value = selectedPage.value.price_list;
        }
      }
    } catch (e) {}
  }

  if (!selectedPage.value) {
    loading.value = true;
  }

  try {
    const payload = {
      name,
    };
    if (sessionToken) {
      payload.session_token = sessionToken;
    }
    if (webCode) payload.web_code = webCode;
    if (dynamicPw) payload.pw = dynamicPw;

    const res = await fetch('/api/method/employee_management.api.get_custom_web_pages', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error('Failed to load page details');
    const data = await res.json();
    const pageMsg = data.message || null;
    if (pageMsg && pageMsg.session_expired) {
      clearGlobalSession();
      removeCachedPage(cacheKey);
    }
    handlePageResponse(pageMsg, name, webCode);
  } catch (e) {
    console.error(e);
    error.value = `Failed to fetch '${name}' data from the server.`;
    showError(error.value);
  } finally {
    loading.value = false;
  }
}

const submitPassword = async () => {
  if (authenticating.value) return;
  const username = enteredUsername.value.trim();
  const pwd = enteredPassword.value.trim();
  if (!username) {
    passwordError.value = 'Please enter your email address or username.';
    return;
  }
  if (!pwd) {
    passwordError.value = 'Please enter password.';
    return;
  }
  authenticating.value = true;
  passwordError.value = '';

  try {
    const webCode = getEffectiveWebCode();

    const payload = {
      name: props.pageName,
      username: username,
      password: pwd,
    };
    if (webCode) payload.web_code = webCode;

    const res = await fetch('/api/method/employee_management.api.get_custom_web_pages', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      passwordError.value = (errData && errData.message && errData.message.error) || 'Password does not match.';
      return;
    }

    const data = await res.json();
    const pageMsg = data.message || null;

    if (pageMsg && pageMsg.is_deactivated) {
      isDeactivated.value = true;
      isProtected.value = false;
      isAuthorized.value = false;
      selectedPage.value = pageMsg;
      removeCachedPage(`hns_page_${props.pageName}`);
      return;
    }

    if (pageMsg && pageMsg.is_authorized) {
      const resolvedUser = pageMsg.login_user ? { ...pageMsg.login_user } : { user_name: username, email: username };
      if (!resolvedUser.email && username && username.includes('@')) {
        resolvedUser.email = username.trim();
      }
      setGlobalSession(
        pageMsg.session_token,
        resolvedUser,
        pwd
      );
      if (username && username.includes('@')) {
        setFeedbackContact(username.trim(), '');
      }

      passwordError.value = '';
      enteredPassword.value = '';

      if (pageMsg.price_list) {
        priceListMap.value = pageMsg.price_list;
      }

      // Track Login Activity
      try {
        const logData = await collectLogData();
        const dyn = getDynamicUrlDetails();

        fetch('/api/method/employee_management.api.track_web_page_activity', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
          },
          body: JSON.stringify({
            web_page: props.pageName || pageMsg.name,
            event_type: 'Login',
            session_token: pageMsg.session_token || '',
            user: dyn.user_email || pageMsg.login_user?.name || username,
            web_code: webCode,
            log: logData,
            dynamic: dyn.dynamic,
            user_email: dyn.user_email || null,
          }),
        }).catch(() => {});
      } catch (err) {}

      handlePageResponse(pageMsg, props.pageName, webCode);
    } else {
      passwordError.value = (pageMsg && pageMsg.error) || 'Password does not match.';
    }
  } catch (e) {
    console.error('Password verification error:', e);
    passwordError.value = 'Verification failed. Please try again.';
  } finally {
    authenticating.value = false;
  }
}

const handleLogout = async () => {
  const sessionToken = getGlobalSessionToken();
  const loggedInUser = selectedPage.value?.login_user?.name || getGlobalUser() || '';
  const currentPageName = props.pageName || selectedPage.value?.name || '';
  const urlWebCode = extractWebCodeFromUrl(props.token);

  clearGlobalSession();
  clearStoredWebCode();

  enteredUsername.value = '';
  enteredPassword.value = '';
  passwordError.value = '';
  priceListMap.value = {};
  userFeedbacks.value = [];
  isAuthorized.value = false;
  isProtected.value = false;
  selectedPage.value = null;
  loading.value = true;
  emit('logout');

  try {
    const logData = await collectLogData();
    await fetch('/api/method/employee_management.api.logout_web_page_user', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
      body: JSON.stringify({
        session_token: sessionToken || '',
        web_page: currentPageName,
        user: loggedInUser,
        web_code: urlWebCode,
        log: logData,
      }),
    });
  } catch (e) {}

  await fetchPageData(props.pageName, true);
}

watch(() => props.pageName, (newName) => {
  failedImages.value = new Set();
  enteredUsername.value = '';
  enteredPassword.value = '';
  passwordError.value = '';
  isProtected.value = false;
  isAuthorized.value = true;
  isDeactivated.value = false;
  fetchPageData(newName);
}, { immediate: true })

watch(() => props.initialPageData, (newData) => {
  if (newData && (newData.name === props.pageName || newData.route === props.pageName)) {
    const webCode = getEffectiveWebCode();
    const sessionToken = getGlobalSessionToken();

    if (newData.is_protected && !newData.is_authorized && sessionToken) {
      fetchPageData(props.pageName);
      return;
    }
    handlePageResponse(newData, props.pageName, webCode);
  }
})

const cleanupEffects = () => {
  styleTags.forEach(t => t.remove())
  scriptTags.forEach(t => t.remove())
  styleTags = []
  scriptTags = []
}

let jsTimeout = null;

const applyStylesAndScripts = (sections) => {
  cleanupEffects()
  if (jsTimeout) clearTimeout(jsTimeout)

  if (selectedPage.value && selectedPage.value.css) {
    const s = document.createElement('style')
    s.id = 'hns-dynamic-page-main-css'
    s.textContent = selectedPage.value.css
    document.head.appendChild(s)
    styleTags.push(s)
  }

  if (sections && sections.length > 0) {
    sections.forEach((section, index) => {
      if (section.css) {
        const s = document.createElement('style')
        s.id = 'hns-dynamic-page-css-' + index
        s.textContent = section.css
        document.head.appendChild(s)
        styleTags.push(s)
      }
    })
  }

  jsTimeout = setTimeout(() => {
    if (selectedPage.value && selectedPage.value.js) {
      const script = document.createElement('script')
      script.id = 'hns-dynamic-page-main-js'
      script.textContent = `(async function() {\n  try {\n    ${selectedPage.value.js}\n  } catch(e) {\n    console.error("Error in main page dynamic JS:", e);\n  }\n})();`
      document.body.appendChild(script)
      scriptTags.push(script)
    }

    if (sections && sections.length > 0) {
      sections.forEach((section, index) => {
        if (section.js) {
          const script = document.createElement('script')
          script.id = 'hns-dynamic-page-js-' + index
          script.textContent = `(async function() {\n  try {\n    ${section.js}\n  } catch(e) {\n    console.error("Error in section dynamic JS:", e);\n  }\n})();`
          document.body.appendChild(script)
          scriptTags.push(script)
        }
      })
    }
  }, 400)
}

watch(activeSections, async (newSecs) => {
  await nextTick()
  applyStylesAndScripts(newSecs)
}, { immediate: true })

const handleHashOrPopState = () => {
  const enforcedCode = getEnforcedPartyWebCode()
  const urlCode = extractWebCodeFromUrl(props.token)
  if (enforcedCode && !urlCode) {
    ensureWebCodeInUrl(enforcedCode)
    if (selectedPage.value?.web_code !== enforcedCode) {
      fetchPageData(props.pageName, true)
    }
  } else if (urlCode && urlCode !== (selectedPage.value?.web_code || '')) {
    fetchPageData(props.pageName, true)
  }
  navigateToUrlTarget(true)
}

const isUserDropdownOpen = ref(false)
const isFallbackUserDropdownOpen = ref(false)
const bannerUserDropdownRef = ref(null)
const fallbackUserDropdownRef = ref(null)

const toggleUserDropdown = () => {
  isUserDropdownOpen.value = !isUserDropdownOpen.value
}

const toggleFallbackUserDropdown = () => {
  isFallbackUserDropdownOpen.value = !isFallbackUserDropdownOpen.value
}

const closeAllUserDropdowns = (e) => {
  if (bannerUserDropdownRef.value && !bannerUserDropdownRef.value.contains(e.target)) {
    isUserDropdownOpen.value = false
  }
  if (fallbackUserDropdownRef.value && !fallbackUserDropdownRef.value.contains(e.target)) {
    isFallbackUserDropdownOpen.value = false
  }
}

const handleOverallFeedbackClick = () => {
  isUserDropdownOpen.value = false
  isFallbackUserDropdownOpen.value = false
  if (typeof fetchUserFeedbackHistory === 'function') {
    fetchUserFeedbackHistory(true)
  }
  openFeedbackModal(
    { page_title: 'Overall Feedback', section: 'Overall Feedback' },
    'form',
    { section: 'Overall Feedback' }
  )
}

const handleDropdownLogout = () => {
  isUserDropdownOpen.value = false
  isFallbackUserDropdownOpen.value = false
  handleLogout()
}

onMounted(() => {
  window.addEventListener('scroll', onScrollThrottled, { passive: true })
  window.addEventListener('resize', updateBannerHeight, { passive: true })
  window.addEventListener('resize', scheduleVerticalTabHeightUpdate, { passive: true })
  window.addEventListener('hashchange', handleHashOrPopState)
  window.addEventListener('popstate', handleHashOrPopState)
  document.addEventListener('click', closeAllUserDropdowns)
  updateBannerHeight()
  scheduleVerticalTabHeightUpdate()
  if (typeof document !== 'undefined' && document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => {
      scheduleVerticalTabHeightUpdate()
    })
  }
  navigateToUrlTarget(false)
})

onUnmounted(() => {
  cleanupEffects()
  window.removeEventListener('scroll', onScrollThrottled)
  window.removeEventListener('resize', updateBannerHeight)
  window.removeEventListener('resize', scheduleVerticalTabHeightUpdate)
  window.removeEventListener('hashchange', handleHashOrPopState)
  window.removeEventListener('popstate', handleHashOrPopState)
  document.removeEventListener('click', closeAllUserDropdowns)
  if (bannerResizeObserver) {
    bannerResizeObserver.disconnect()
    bannerResizeObserver = null
  }
  if (verticalTabResizeObserver) {
    verticalTabResizeObserver.disconnect()
    verticalTabResizeObserver = null
  }
  if (verticalTabHeightRaf) {
    cancelAnimationFrame(verticalTabHeightRaf)
    verticalTabHeightRaf = null
  }
  if (clickScrollTimeout) clearTimeout(clickScrollTimeout)
})
</script>

<style scoped>

.custom-page-wrapper {
  width: 100%;
}

.custom-sections-wrapper {
  width: 100%;
  margin: 20px 0;
  padding: 0;
}

/* Full Width Sticky Page Title Banner on Top of Page */
.hns-full-page-wrapper {
  width: 100%;
}

.has-top-sticky-banner {
  --hns-top-sticky-banner-height: 4.5rem;
}

.hns-top-sticky-banner {
  position: -webkit-sticky;
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 1000;
  display: block;
  background-color: var(--group-title-color, var(--section-title-color, #1e3a8a));
  color: var(--section-title-font-color, #ffffff);
  text-align: center;
  padding: 0.85rem 1.75rem;
  border-radius: 0;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  box-sizing: border-box;
  margin: 0;
}

.hns-top-banner-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  max-width: 100%;
  position: relative;
  box-sizing: border-box;
}

.hns-top-banner-spacer {
  flex: 1;
  min-width: 0;
  display: flex;
}

.hns-top-sticky-title {
  margin: 0;
  padding: 0;
  font-size: 1.5rem;
  font-weight: 700;
  color: inherit;
  text-transform: uppercase;
  line-height: 1.25;
  letter-spacing: 0.5px;
  text-align: center;
  white-space: nowrap;
}

.hns-top-banner-user-wrap {
  flex: 1;
  min-width: 0;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.banner-user-section {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
}

.banner-user-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  border: 1px solid rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(4px);
  color: #ffffff;
  padding: 0.35rem 0.75rem;
  border-radius: 6px;
  font-size: 0.84rem;
  line-height: 1.2;
}

.banner-user-pill strong {
  font-weight: 700;
  color: #ffffff;
}

.banner-logout-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  background: #ffffff;
  color: #dc2626;
  border: 1px solid rgba(220, 38, 38, 0.2);
  border-radius: 6px;
  padding: 0.35rem 0.75rem;
  font-size: 0.84rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s ease;
  white-space: nowrap;
}

.banner-logout-btn:hover {
  background: #fee2e2;
  color: #b91c1c;
  border-color: #fca5a5;
  transform: translateY(-1px);
}

@media (max-width: 900px) {
  .hns-top-sticky-banner {
    padding: 0.65rem 1rem !important;
  }
  .hns-top-banner-content {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 0.75rem !important;
  }
  .hns-top-banner-spacer {
    display: none !important;
  }
  .hns-top-sticky-title {
    font-size: 1.1rem !important;
    line-height: 1.25 !important;
    text-align: left !important;
    white-space: normal !important;
    word-break: break-word !important;
    flex: 1 1 auto !important;
    min-width: 0 !important;
  }
  .hns-top-banner-user-wrap {
    flex: 0 0 auto !important;
    width: auto !important;
    display: flex !important;
    justify-content: flex-end !important;
    align-items: center !important;
  }
}

.hns-sticky-page-title-banner {
  position: -webkit-sticky;
  position: sticky;
  top: 1.25rem;
  z-index: 30;
  display: block;
  background-color: var(--group-title-color, var(--section-title-color, #1e3a8a));
  color: var(--section-title-font-color, #ffffff);
  text-align: center;
  padding: 1.2rem 1rem;
  font-size: 1.5rem;
  font-weight: 700;
  text-transform: uppercase;
  border-radius: 6px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.12);
  width: 100%;
  box-sizing: border-box;
  margin-top: 0;
  margin-bottom: 1.5rem;
}

.hns-sticky-page-title-text {
  margin: 0;
  padding: 0;
  font-size: inherit;
  font-weight: inherit;
  color: inherit;
  text-transform: inherit;
  line-height: 1.25;
}

.custom-section-title {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--group-title-color, var(--section-title-color, #1e3a8a));
  color: var(--section-title-font-color, #ffffff);
  text-align: center;
  padding: 1.2rem 1rem;
  font-size: 1.5rem;
  font-weight: 700;
  text-transform: uppercase;
  border-radius: 6px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  width: 100%;
  box-sizing: border-box;
  margin-top: 2.5rem;
  margin-bottom: 1.5rem;
}

.custom-section-title > span {
  flex: 1;
  text-align: center;
}

.custom-section-title > .hns-qr-btn.banner {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
}

.custom-section-title:first-child,
.attachment-section-container > .custom-section-title:first-of-type {
  margin-top: 0;
}

.custom-section-subtitle {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--sub-group-title-color, var(--section-subtitle-color, #118ab2));
  color: #ffffff !important;
  text-align: center;
  padding: 0.8rem 1rem;
  font-size: 1.15rem;
  font-weight: 600;
  border-radius: 6px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  width: 100%;
  box-sizing: border-box;
  margin-top: 10px;
  margin-bottom: 15px;
}

.custom-section-subtitle > span {
  flex: 1;
  text-align: center;
}

.custom-section-subtitle > .hns-qr-btn.icon {
  position: absolute;
  right: 0.85rem;
  top: 50%;
  transform: translateY(-50%);
  color: #ffffff;
  opacity: 0.85;
}

.custom-section-subtitle > .hns-qr-btn.icon:hover {
  opacity: 1;
  background: rgba(255, 255, 255, 0.2);
}

.custom-section-body {
  display: flex;
  flex-direction: row;
  gap: 40px;
  align-items: flex-start;
}

.custom-section-body.media-only {
  flex-direction: column;
  align-items: center;
  justify-content: center;
  width: 100%;
}

.custom-section-body.media-only .custom-section-media {
  flex: 0 0 100%;
  max-width: 960px;
  width: 100%;
  margin: 0 auto;
}

.custom-section-body.media-only .custom-section-media iframe {
  width: 100%;
  aspect-ratio: 16 / 9;
  min-height: 520px;
  border-radius: 12px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
}

.custom-section-body.has-both-media {
  align-items: flex-start;
  gap: 0;
}

.custom-section-body.media-right {
  flex-direction: row-reverse;
}

.custom-section-body.full-width {
  flex-direction: column;
}

.custom-section-media {
  flex: 0 0 48%;
  max-width: 48%;
}

.custom-section-body.has-both-media .custom-section-media {
  flex: 1;
  max-width: 30%;
  display: flex;
  flex-direction: column;
}

.custom-section-body.has-both-media .custom-section-content {
  flex: 1.5;
  max-width: 100%;
  padding: 0 20px;
}

.custom-section-media img {
  width: 100%;
  height: auto;
  border: 0;
  display: block;
  border-radius: 16px;
}

.custom-section-media iframe {
  width: 100%;
  aspect-ratio: 16 / 9;
  min-height: 360px;
  border: 0;
  display: block;
  border-radius: 16px;
}

.custom-section-body.has-both-media {
  align-items: flex-start;
}

.custom-section-body.has-both-media .custom-section-media iframe,
.custom-section-body.has-both-media .custom-section-media .custom-media-video-player,
.custom-section-body.has-both-media .custom-section-media .custom-media-card,
.custom-section-body.has-both-media .custom-section-media .custom-pdf-container,
.custom-section-body.has-both-media .custom-section-media .custom-pdf-big-box {
  width: 100%;
  height: 280px;
  min-height: 280px;
  max-height: 280px;
  border-radius: 16px;
  box-sizing: border-box;
}

.custom-section-body.has-both-media .custom-section-media .custom-media-card {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.custom-section-body.has-both-media .custom-section-media .media-preview-container {
  flex: 1;
  width: 100%;
  height: 100%;
  min-height: 0;
  display: flex;
  overflow: hidden;
}

.custom-section-body.has-both-media .custom-section-media .media-preview-container .media-link-overlay {
  width: 100%;
  height: 100%;
  display: flex;
}

.custom-section-body.has-both-media .custom-section-media img.custom-media-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 16px;
  display: block;
}

.custom-section-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
}

@media (max-width: 768px) {
  .custom-section-body,
  .custom-section-body.media-right,
  .custom-section-body.full-width,
  .custom-section-body.has-both-media {
    flex-direction: column !important;
    gap: 1.5rem !important;
    width: 100% !important;
  }
  .custom-section-media,
  .custom-section-body.has-both-media .custom-section-media {
    max-width: 100% !important;
    flex: 0 0 100% !important;
    width: 100% !important;
    display: flex;
    justify-content: center;
  }
  .custom-section-body.has-both-media .custom-section-content,
  .custom-section-content {
    max-width: 100% !important;
    flex: 0 0 100% !important;
    width: 100% !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: flex-start !important;
    padding: 0 !important;
  }
  .custom-section-body.media-only .custom-section-media iframe {
    min-height: 260px;
  }
  .custom-section-media iframe {
    min-height: 240px;
  }
  .custom-section-body.has-both-media .custom-section-media .custom-media-card,
  .custom-section-body.has-both-media .custom-section-media iframe,
  .custom-section-body.has-both-media .custom-section-media .custom-media-video-player,
  .custom-section-body.has-both-media .custom-section-media .custom-pdf-big-box {
    min-height: 240px;
    height: auto;
  }
}

.hero-banner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background-color: var(--main-title-bg, #2b394f);
  background-image: 
    linear-gradient(45deg, rgba(0,0,0,0.1) 25%, transparent 25%, transparent 75%, rgba(0,0,0,0.1) 75%, rgba(0,0,0,0.1)), 
    linear-gradient(45deg, rgba(0,0,0,0.1) 25%, transparent 25%, transparent 75%, rgba(0,0,0,0.1) 75%, rgba(0,0,0,0.1));
  background-size: 400px 400px;
  background-position: 0 0, 200px 200px;
    padding: 4rem 10%;
    color: var(--main-title-font-color, #111827);
    min-height: 280px;
}

.hero-banner.no-image {
  justify-content: center;
  text-align: center;
}

.hero-content {
  flex: 1;
  max-width: 60%;
}

.hero-banner.no-image .hero-content {
  max-width: 100%;
}

.hero-title {
    font-size: 2.4rem;
    font-weight: 500;
    line-height: 1.3;
    margin: 0;
    color: var(--main-title-font-color, #111827);
  }

.hero-image {
  flex: 0 0 35%;
  display: flex;
  justify-content: flex-end;
}

.hero-image img {
  max-width: 100%;
  max-height: 350px;
  object-fit: contain;
}

@media (max-width: 768px) {
  .hero-banner {
    flex-direction: column;
    text-align: center;
    padding: 3rem 5%;
  }
  .hero-content {
    max-width: 100%;
    margin-bottom: 2rem;
  }
  .hero-image {
    flex: 0 0 100%;
    justify-content: center;
  }
  .hero-title {
    font-size: 1.8rem;
  }
}

.hns-page-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 1.25rem;
  box-sizing: border-box;
  font-family: 'Inter', sans-serif;
  color: #111827;
}

.loading-state {
  text-align: center;
  padding: 4rem;
  color: #6b7280;
}



.spinner {
  width: 2rem;
  height: 2rem;
  border: 3px solid #e5e7eb;
  border-top-color: #3b82f6;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin: 0 auto 1rem auto;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.active-page-view {
  display: flex;
  flex-direction: column;
}

.main-page-content {
  background: transparent;
  border: none;
  color: #334155;
  line-height: 1.8;
  font-size: 1.05rem;
  margin-bottom: 1.5rem;
}

.main-page-content h1,
.main-page-content h2,
.main-page-content h3 {
  color: #0f172a;
  font-weight: 700;
  margin-top: 1.5rem;
  margin-bottom: 1rem;
  letter-spacing: -0.02em;
}

.main-page-content p {
  margin-bottom: 1.25rem;
}

.video-section,
.main-page-content iframe,
.section-html-content iframe {
  width: 100%;
  max-width: 900px;
  
  border-radius: 16px;
  overflow: hidden;
  margin: 1.5rem auto 2.5rem auto;
  display: block;
  box-shadow: 0 10px 30px rgba(0,0,0,0.05);
  transition: transform 0.4s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.4s ease;
  background-color: #f8fafc;
}

.tab-media-wrapper {
  width: 100%;
  max-width: 900px;
  border-radius: 16px;
  overflow: hidden;
  margin: 1.5rem auto 2.5rem auto;
  display: block;
  box-shadow: 0 10px 30px rgba(0,0,0,0.05);
  transition: transform 0.4s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.4s ease;
  background-color: #ffffff;
}

.video-section,
.tab-media-wrapper iframe,
.main-page-content iframe,
.section-html-content iframe {
  background-color: #000;
}

.tab-media-wrapper img {
  width: 100%;
  height: auto;
  border: 0;
  display: block;
}

.tab-media-wrapper iframe {
  width: 100%;
  aspect-ratio: 16 / 9;
  border: 0;
  display: block;
}





.video-section iframe {
  width: 100%;
  height: 100%;
  border: 0;
}

.tab-layout.has-media {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2.5rem;
  align-items: start;
}

@media (min-width: 992px) {
  .tab-layout.has-media {
    grid-template-columns: 1fr 1fr;
  }
}

.tab-layout.has-media .tab-media-wrapper {
  margin: 0;
  max-width: 100%;
}

.tabs-wrapper {
  width: 100%;
  margin: 0 0 1.5rem 0;
  padding: 0;
}

.tab-group-section {
  margin-bottom: 2rem;
}

.tab-group-section:last-child {
  margin-bottom: 0;
}

.vertical-group {
  margin-bottom: 2rem;
}

.horizontal-group {
  margin-bottom: 2rem;
}

.tab-group-section:last-child .vertical-group,
.tab-group-section:last-child .horizontal-group {
  margin-bottom: 0;
}

.sections-navbar {
  display: flex;
  gap: 0;
  background: transparent;
  padding: 0;
  margin-bottom: 0;
  border-bottom: 1px solid #e2e8f0;
  overflow: visible;
}

.sections-navbar.is-scrollable {
  overflow-x: auto;
  overflow-y: hidden;
  flex-wrap: nowrap;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 #f1f5f9;
}

.sections-navbar.is-scrollable::-webkit-scrollbar {
  height: 6px;
}

.sections-navbar.is-scrollable::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 4px;
}

.sections-navbar.is-scrollable::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}

.sections-navbar.is-scrollable::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.sections-navbar.is-scrollable .section-nav-link {
  flex: 0 0 calc(100% / var(--tab-display-count, 5));
  box-sizing: border-box;
  justify-content: center;
  text-align: center;
  margin-bottom: 0;
}

.section-nav-link {
    background: transparent;
    border: none;
    border-bottom: 4px solid transparent;
    padding: 1rem 1.5rem;
  cursor: pointer;
  font-weight: 600;
  color: var(--tabs-font-color, #334155);
  transition: all 0.2s;
  border-radius: 0;
  font-size: 0.95rem;
  position: relative;
  margin-bottom: -1px;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.section-nav-link:hover {
  background: #f1f5f9;
}

.section-nav-link.active {
    background: #ffffff;
    color: var(--group-title-color, #1e3a8a);
    border-bottom-color: var(--group-title-color, #1e3a8a);
    box-shadow: none;
}

.section-nav-link:hover:not(.active) {
    color: var(--sub-group-title-color, #118ab2);
}

.horizontal-viewport {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 0 12px 12px 12px;
  padding: 2.5rem;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.4s ease;
  position: relative;
  display: flex;
  flex-direction: column;
  margin-top: -1px;
  min-width: 0;
  max-width: 100%;
  box-sizing: border-box;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 #f1f5f9;
}

.horizontal-viewport::-webkit-scrollbar {
  height: 6px;
}

.horizontal-viewport::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 4px;
}

.horizontal-viewport::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}

.horizontal-viewport::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}
.custom-section .custom-section-subtitle,
.horizontal-viewport .custom-section-subtitle,
.section-viewport .custom-section-subtitle {
  margin-top: 0;
  margin-bottom: 25px;
}

.viewport-wrapper {
  display: flex;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  margin-bottom: 1.5rem;
}

.tab-group-section:last-child .viewport-wrapper {
  margin-bottom: 0;
}

.vertical-sidebar {
  flex: 0 0 320px;
  background: #f8fafc;
  border-right: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
}

.sidebar-links {
  display: flex;
  flex-direction: column;
}

.sidebar-links.is-scrollable {
  overflow-y: auto;
  overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 #f1f5f9;
}

.sidebar-links.is-scrollable .sidebar-nav-link {
  flex-shrink: 0;
}

.sidebar-links.is-scrollable::-webkit-scrollbar {
  width: 6px;
}

.sidebar-links.is-scrollable::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 4px;
}

.sidebar-links.is-scrollable::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}

.sidebar-links.is-scrollable::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.sidebar-nav-link {
  background: transparent;
  border: none;
  border-bottom: 1px solid #e2e8f0;
  padding: 1.25rem 1.5rem;
  cursor: pointer;
  font-weight: 600;
  color: var(--tabs-font-color, #334155);
  transition: all 0.2s;
  text-align: left;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 0.95rem;
  border-left: 4px solid transparent;
}

.sidebar-nav-link:last-child {
  border-bottom: none;
}

.tab-icon {
  width: 16px;
  height: 16px;
  color: #94a3b8;
  transition: color 0.2s;
}

.sidebar-nav-link:hover {
  background: #f1f5f9;
}

.sidebar-nav-link.active {
  background: #ffffff;
  color: var(--group-title-color, #1e3a8a);
  border-left-color: var(--group-title-color, #1e3a8a);
  font-weight: 600;
}

.sidebar-nav-link.active .tab-icon {
  color: var(--group-title-color, #1e3a8a);
}

.sidebar-nav-link:hover:not(.active) {
  background: #f8fafc;
  color: var(--sub-group-title-color, #118ab2);
}

.sidebar-nav-link:hover:not(.active) .tab-icon {
  color: var(--sub-group-title-color, #118ab2);
}

.section-viewport {
  flex: 1;
  min-width: 0;
  max-width: 100%;
  box-sizing: border-box;
  padding: 2.5rem;
  background: #ffffff;
  display: flex;
  flex-direction: column;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 #f1f5f9;
}

.section-viewport::-webkit-scrollbar {
  height: 6px;
}

.section-viewport::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 4px;
}

.section-viewport::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}

.section-viewport::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.section-html-content {
  color: #334155;
  line-height: 1.7;
}

.section-html-content > *:first-child {
  margin-top: 0;
}

@media (max-width: 768px) {
  .viewport-wrapper {
    flex-direction: column;
  }
  .vertical-sidebar {
    flex: none;
    border-right: none;
    border-bottom: 1px solid #e2e8f0;
  }
}

.loading-state {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 50vh;
  color: #64748b;
}

.spinner {
  width: 3rem;
  height: 3rem;
  border: 4px solid #e2e8f0;
  border-top-color: #3b82f6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.page-fade-enter-active,
.page-fade-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.page-fade-enter-from,
.page-fade-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

.custom-page-wrapper :deep(h1) { color: var(--h1-color, inherit); }
.custom-page-wrapper :deep(h2) { color: var(--h2-color, #ffffff); }
.custom-page-wrapper :deep(h3) { color: var(--h3-color, inherit); }
.custom-page-wrapper :deep(h4) { color: var(--h4-color, inherit); }
.custom-page-wrapper :deep(h5) { color: var(--h5-color, inherit); }
.custom-page-wrapper :deep(p) { color: var(--p-color, inherit); }

.premium-section {
  background: #ffffff;
  padding: 32px;
  border-radius: 12px;
  margin-top: 2rem;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
}

.section-header {
  margin-bottom: 24px;
  display: flex;
  align-items: center;
}

.section-header.clickable {
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: opacity 0.2s;
}
.section-header.clickable:hover {
  opacity: 0.8;
}

.section-header h3 {
  color: #0f172a;
  font-size: 18px;
  font-weight: 700;
  margin: 0;
}

.section-content {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.chevron {
  transition: transform 0.3s ease;
  color: #64748b;
  display: flex;
  align-items: center;
}
.chevron.open {
  transform: rotate(180deg);
}
.collapsible-section .section-content {
  margin-top: 16px;
  animation: fadeIn 0.3s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(-10px); }
  to { opacity: 1; transform: translateY(0); }
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
  gap: 16px;
  margin-bottom: 20px;
}

.gallery-item {
  display: block;
  border-radius: 12px;
  overflow: hidden;
  aspect-ratio: 1;
  position: relative;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.4s ease;
}

.gallery-item:hover img {
  transform: scale(1.08);
}

.document-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.document-card {
  display: flex;
  align-items: center;
  padding: 16px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  text-decoration: none;
  transition: all 0.2s;
}

.document-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 4px 12px rgba(0,0,0,0.03);
  transform: translateY(-2px);
}

.doc-icon {
  width: 48px;
  height: 48px;
  background: #f0f9ff;
  color: #0284c7;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 16px;
}

.doc-icon svg {
  width: 24px;
  height: 24px;
}

.doc-info {
  flex: 1;
  overflow: hidden;
}

.doc-info h4 {
  margin: 0 0 4px;
  color: #0f172a;
  font-size: 15px;
  font-weight: 600;
}

.doc-arrow {
  color: #94a3b8;
  display: flex;
  align-items: center;
  margin-left: 12px;
}

.doc-arrow svg {
  width: 20px;
  height: 20px;
}

.attachment-section-container {
  margin: 1.5rem 0 2.5rem 0;
  font-family: inherit;
}

.attachment-section-container:first-child,
.attachments-wrapper .attachment-section-container:first-child {
  margin-top: 0;
}
.attachment-main-banner {
  background-color: #032b5f;
  color: #ffffff;
  text-align: center;
  padding: 1.2rem;
  margin-bottom: 2rem;
}
.attachment-main-banner h2 {
  margin: 0;
  font-size: 1.8rem;
  font-weight: 700;
  letter-spacing: 1px;
}
.attachment-general-links {
  display: grid;
  grid-template-columns: repeat(var(--attachment-cols, 2), minmax(0, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}
.attachment-link {
  color: var(--group-title-color, #1e3a8a);
  text-decoration: underline;
  font-size: 0.95rem;
  transition: color 0.2s;
}
.attachment-link:hover {
  color: var(--sub-group-title-color, #118ab2);
}
.attachment-columns {
  display: grid;
  grid-template-columns: repeat(var(--attachment-cols, 2), minmax(0, 1fr));
  gap: 2rem;
  align-items: start;
}

@media (max-width: 768px) {
  .attachment-columns {
    grid-template-columns: 1fr !important;
  }
}

.show-more-container {
  text-align: center;
  margin-top: 1.5rem;
}

.show-more-btn {
  background-color: var(--group-title-color, #1e3a8a);
  color: white;
  padding: 0.6rem 1.2rem;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
  transition: background-color 0.2s;
  font-size: 0.95rem;
}
.show-more-btn:hover {
  background-color: var(--sub-group-title-color, #118ab2);
}
.attachment-column {
  display: flex;
  flex-direction: column;
  min-width: 0;
}
.column-header {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--sub-group-title-color, var(--section-subtitle-color, #118ab2));
  color: #ffffff;
  text-align: center;
  padding: 0.85rem 1rem;
  border-radius: 8px;
  margin-bottom: 1.5rem;
}
.column-header h3 {
  margin: 0;
  font-size: 1.15rem;
  font-weight: 600;
  flex: 1;
  text-align: center;
}
.column-header > .hns-qr-btn.banner {
  position: absolute;
  right: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
}
.column-links {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
  padding: 0 0.5rem;
}

.custom-page-wrapper :deep(.domains-grid) {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
  align-items: start;
}

.custom-page-wrapper :deep(.domain-item) {
  text-align: center;
  background: #ffffff;
  padding: 15px;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
}

.custom-page-wrapper :deep(.domain-item h4) {
  margin-bottom: 12px;
  font-size: 1.1rem;
  color: #1e3a8a;
}

.custom-page-wrapper :deep(.domain-item img) {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
}

@media (max-width: 768px) {
  .custom-page-wrapper :deep(.domains-grid) {
    grid-template-columns: 1fr;
  }
}

.attachment-image-link {
  display: block;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
  transition: transform 0.2s, box-shadow 0.2s;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  text-decoration: none;
}

.attachment-preview-img {
  width: 100% !important;
  max-width: 100% !important;
  height: auto !important;
  border-radius: 8px;
  background-color: #f8f9fa;
  display: block !important;
  border-bottom: 1px solid #e2e8f0;
}
.attachment-image-label {
  padding: 10px 12px;
  font-weight: 500;
  font-size: 0.9rem;
  color: #334155;
  text-align: center;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.standalone-img {
  display: block;
  width: 100% !important;
  max-width: 100% !important;
  height: auto !important;
  object-fit: contain !important;
  border-radius: 8px;
  background-color: #f8f9fa;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
  margin-bottom: 1rem;
  background: #ffffff;
  cursor: default !important;
  border: 1px solid #e2e8f0;
}

.attachment-general-links > * {
  min-width: 0;
}

.price-badge {
  background: #ffffff;
  padding: 6px 16px;
  border-radius: 30px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.15);
  display: flex;
  align-items: center;
  gap: 10px;
  border: 2px solid #f8fafc;
  font-family: inherit;
  margin-left: auto;
  white-space: nowrap;
  flex-shrink: 0;
}
.custom-section-subtitle {
  display: flex !important;
  justify-content: center;
  align-items: center;
  gap: 10px;
  text-align: center;
}
.custom-section-subtitle:has(.price-badge) {
  justify-content: space-between;
}
.subtitle-text {
  flex: 1;
  text-align: center;
}
.custom-section {
  position: relative;
  width: 100%;
  box-sizing: border-box;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  overflow: hidden;
  margin-bottom: 2.5rem;
  padding: 2.5rem;
}

.custom-section-body {
  display: flex;
  flex-direction: row;
  gap: 2.5rem;
  align-items: flex-start;
  padding: 0;
}

.section-price-bottom {
  padding: 0 !important;
  margin-top: 1.5rem;
}

.desktop-tabs {
  display: block;
}

.mobile-accordion {
  display: none;
}

.mobile-accordion-group {
  display: flex;
  flex-direction: column;
  width: 100%;
  gap: 0;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  overflow: hidden;
  background: #ffffff;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  margin-bottom: 2rem;
}

.mobile-accordion-item {
  width: 100%;
  border-bottom: 1px solid #e2e8f0;
}

.mobile-accordion-item:last-child {
  border-bottom: none;
}

.mobile-accordion-header {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.1rem 1.25rem;
  background: #f8fafc;
  border: none;
  cursor: pointer;
  text-align: left;
  font-weight: 600;
  font-size: 0.95rem;
  color: var(--tabs-font-color, #334155);
  transition: all 0.2s ease;
  border-left: 4px solid transparent;
}

.mobile-accordion-header:hover {
  background: #f1f5f9;
}

.mobile-accordion-header.is-active {
  background: #ffffff;
  color: var(--group-title-color, #1e3a8a);
  border-left-color: var(--group-title-color, #1e3a8a);
}

.mobile-accordion-header.is-active .tab-icon {
  color: var(--group-title-color, #1e3a8a);
}

.mobile-accordion-header:hover:not(.is-active) {
  color: var(--sub-group-title-color, #118ab2);
}

.mobile-accordion-title-wrap {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  flex: 1;
}

.mobile-accordion-chevron {
  width: 18px;
  height: 18px;
  color: #94a3b8;
  transition: transform 0.25s ease, color 0.2s ease;
  flex-shrink: 0;
}

.mobile-accordion-header.is-active .mobile-accordion-chevron {
  transform: rotate(180deg);
  color: var(--tabs-color, #1e3a8a);
}

.mobile-accordion-body {
  padding: 1.5rem 1.25rem 1.25rem 1.25rem;
  background: #ffffff;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  animation: accordionFadeIn 0.25s ease-out;
}

@keyframes accordionFadeIn {
  from {
    opacity: 0;
    transform: translateY(-6px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .desktop-tabs {
    display: none !important;
  }
  .mobile-accordion {
    display: block !important;
  }
  .custom-section-body {
    flex-direction: column;
    padding: 0;
    gap: 1.5rem;
  }
  .custom-section {
    padding: 1.5rem 1.25rem !important;
    margin-bottom: 1.5rem;
  }
}
.price-original {
  text-decoration: line-through;
  text-decoration-color: #ef4444;
  text-decoration-thickness: 2px;
  color: #64748b;
  font-size: 0.95rem;
  font-weight: 600;
}
.price-special, .price-selling {
  color: #16a34a;
  font-weight: 800;
  font-size: 1.15rem;
}
.price-discount {
  color: #dc2626;
  font-weight: 700;
  font-size: 0.85rem;
  background: #fee2e2;
  padding: 2px 8px;
  border-radius: 12px;
  letter-spacing: 0.5px;
  white-space: nowrap;
  flex-shrink: 0;
}

.price-info-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #64748b;
  margin-left: 4px;
}
.price-info-wrapper:hover .price-info-icon {
  color: #3b82f6;
}
.price-info-tooltip {
  visibility: hidden;
  opacity: 0;
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 10px;
  background-color: #ffffff;
  color: #1e293b;
  text-align: left;
  padding: 10px 14px;
  border-radius: 8px;
  z-index: 1000;
  width: max-content;
  max-width: 300px;
  font-size: 0.85rem;
  line-height: 1.4;
  box-shadow: 0 4px 15px rgba(0,0,0,0.15);
  transition: opacity 0.2s, visibility 0.2s;
  pointer-events: none;
  border: 1px solid #e2e8f0;
}
.price-info-wrapper:hover .price-info-tooltip {
  visibility: visible;
  opacity: 1;
}
.price-info-tooltip::after {
  content: "";
  position: absolute;
  bottom: 100%;
  right: 6px;
  border-width: 6px;
  border-style: solid;
  border-color: transparent transparent #ffffff transparent;
}
.price-info-tooltip::before {
  content: "";
  position: absolute;
  bottom: 100%;
  right: 5px;
  border-width: 7px;
  border-style: solid;
  border-color: transparent transparent #e2e8f0 transparent;
  z-index: -1;
}


.tab-price-bottom {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  align-self: flex-end;
  margin-top: auto;
  margin-right: -1.6rem;
  margin-bottom: -1.6rem;
  padding-top: 1.5rem;
  gap: 12px;
}
.tab-price-bottom .price-badge {
  margin-left: 0 !important;
  white-space: nowrap;
}
.tab-price-bottom .price-info-tooltip {
  top: auto;
  bottom: calc(100% + 10px);
  margin-top: 0;
  margin-bottom: 0;
  right: 0;
  left: auto;
  max-width: 280px;
  width: max-content;
  white-space: normal;
  word-break: break-word;
  overflow-wrap: break-word;
  box-sizing: border-box;
}
.tab-price-bottom .price-info-tooltip::after {
  top: 100%;
  bottom: auto;
  right: 12px;
  border-color: #ffffff transparent transparent transparent;
}
.tab-price-bottom .price-info-tooltip::before {
  top: 100%;
  bottom: auto;
  right: 11px;
  border-color: #e2e8f0 transparent transparent transparent;
}

@media (max-width: 768px) {
  .horizontal-viewport,
  .section-viewport {
    padding: 1.5rem 1.25rem 1.25rem 1.25rem !important;
  }
  .custom-section-subtitle {
    flex-direction: column !important;
    align-items: center !important;
    gap: 12px !important;
  }
  .subtitle-text {
    text-align: center;
    width: 100%;
  }
  .custom-section-subtitle .price-badge {
    margin-left: 0 !important;
    justify-content: center;
    width: 100%;
    box-sizing: border-box;
  }
  .tab-price-bottom {
    display: flex !important;
    flex-wrap: wrap !important;
    align-self: flex-end !important;
    justify-content: flex-end !important;
    align-items: center !important;
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    margin-top: 1.25rem !important;
    margin-right: 0 !important;
    margin-bottom: 0 !important;
    padding-top: 0 !important;
    gap: 8px !important;
  }
  .tab-price-bottom .price-badge {
    margin-left: 0 !important;
    padding: 4px 10px !important;
    gap: 6px !important;
    width: auto !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    white-space: nowrap !important;
  }
  .tab-price-bottom .price-special,
  .tab-price-bottom .price-selling {
    font-size: 0.95rem !important;
  }
  .tab-price-bottom .price-original {
    font-size: 0.78rem !important;
  }
  .tab-price-bottom .price-discount {
    font-size: 0.72rem !important;
    padding: 2px 5px !important;
    white-space: nowrap !important;
  }
  .tab-price-bottom .feedback-badge-standalone {
    padding: 2px 8px !important;
    white-space: nowrap !important;
  }
  .tab-price-bottom .price-feedback-btn.standalone {
    padding: 0.25rem 0.5rem !important;
    font-size: 0.78rem !important;
    gap: 0.35rem !important;
  }
  .tab-price-bottom .price-info-tooltip {
    right: 0 !important;
    left: auto !important;
    max-width: min(250px, calc(100vw - 48px)) !important;
    width: max-content !important;
    white-space: normal !important;
    word-break: break-word !important;
    overflow-wrap: break-word !important;
    box-sizing: border-box !important;
  }
  .tab-price-bottom .price-info-tooltip::after {
    right: 12px !important;
  }
  .tab-price-bottom .price-info-tooltip::before {
    right: 11px !important;
  }
}

@media (max-width: 480px) {
  .tab-price-bottom {
    gap: 6px !important;
  }
  .tab-price-bottom .price-badge {
    padding: 3px 8px !important;
    gap: 5px !important;
  }
  .tab-price-bottom .price-special,
  .tab-price-bottom .price-selling {
    font-size: 0.88rem !important;
  }
  .tab-price-bottom .price-original {
    font-size: 0.74rem !important;
  }
  .tab-price-bottom .price-discount {
    font-size: 0.68rem !important;
    padding: 1px 4px !important;
  }
  .tab-price-bottom .price-feedback-btn.standalone {
    font-size: 0.74rem !important;
    padding: 0.2rem 0.45rem !important;
  }
}




.custom-media-card {
  width: 100%;
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.05);
  border: 1px solid #e2e8f0;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.custom-media-card:hover {
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}

.media-preview-container {
  width: 100%;
  background-color: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.media-link-overlay {
  display: flex;
  width: 100%;
  height: auto;
  align-items: center;
  justify-content: center;
  text-decoration: none;
}

.custom-media-img {
  width: 100%;
  height: auto;
  display: block;
}

.media-placeholder-box {
  width: 100%;
  height: 100%;
  min-height: 200px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 24px;
  box-sizing: border-box;
  background: linear-gradient(135deg, #f8fafc 0%, #edf2f7 100%);
  text-align: center;
}

.tab-media-wrapper .media-placeholder-box {
  min-height: 260px;
  aspect-ratio: 16 / 9;
}

.attachment-placeholder {
  min-height: 160px;
  border-radius: 8px;
}

.placeholder-icon-wrap {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  background: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.06);
  color: #64748b;
  flex-shrink: 0;
}

.placeholder-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: #334155;
  max-width: 90%;
  line-height: 1.4;
  word-break: break-word;
}

.custom-media-card .image-text-link-wrapper {
  margin-top: 0;
  padding: 12px 16px 14px;
  background: #ffffff;
  border-top: 1px solid #f1f5f9;
  width: 100%;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  align-items: center;
}



.attachment-image-card {
  width: 100%;
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border: 1px solid #e2e8f0;
}

.attachment-image-card .image-text-link-wrapper {
  margin-top: 0;
  padding: 10px 12px;
  border-top: 1px solid #f1f5f9;
  background: #ffffff;
}

.attachment-image-card .attachment-image-link {
  border: none;
  box-shadow: none;
  border-radius: 0;
}

.attachment-image-card .standalone-img {
  border: none;
  box-shadow: none;
  border-radius: 0;
  margin-bottom: 0;
}

.attachment-image-block {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
}

.attachment-image-block .attachment-image-link,
.attachment-image-block .standalone-img {
  width: 100%;
}

.attachment-image-block .standalone-img {
  margin-bottom: 0;
}

.image-text-link-wrapper {
  margin-top: 10px;
  width: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.image-text-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  color: var(--group-title-color, #1e3a8a);
  font-size: 0.95rem;
  font-weight: 600;
  text-decoration: underline;
  text-underline-offset: 3px;
  transition: all 0.2s ease;
  cursor: pointer;
  line-height: 1.4;
  word-break: break-word;
}

.image-text-link:hover {
  color: var(--sub-group-title-color, #118ab2);
  text-decoration: underline;
}

.image-text-link-icon {
  flex-shrink: 0;
  stroke-width: 2.2;
}

.tab-media-wrapper .image-text-link-wrapper {
  padding: 10px 14px 14px;
  margin-top: 0;
  background: #ffffff;
}

/* Deactivation Administrative Gate Styles */
.page-deactivated-gate {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 120px);
  padding: 3rem 1.5rem;
  width: 100%;
  box-sizing: border-box;
  background: 
    radial-gradient(circle at 50% 20%, rgba(220, 38, 38, 0.04) 0%, transparent 60%),
    radial-gradient(circle at 80% 80%, rgba(239, 68, 68, 0.03) 0%, transparent 50%),
    #f8fafc;
}

.deactivated-card {
  position: relative;
  background: #ffffff;
  border-radius: 24px;
  box-shadow: 
    0 1px 3px rgba(15, 23, 42, 0.04),
    0 20px 40px -12px rgba(15, 23, 42, 0.12),
    0 0 0 1px rgba(226, 232, 240, 0.85);
  max-width: 460px;
  width: 100%;
  padding: 2.75rem 2.25rem 2.25rem;
  text-align: center;
  box-sizing: border-box;
  overflow: hidden;
  animation: gateCardEntrance 0.35s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

.deact-accent-bar {
  background: linear-gradient(90deg, #991b1b 0%, #dc2626 50%, #f87171 100%);
}

.deact-icon-badge-wrapper {
  display: flex;
  justify-content: center;
  margin-bottom: 1.15rem;
}

.deact-icon-badge {
  width: 68px;
  height: 68px;
  border-radius: 20px;
  background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
  color: #dc2626;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 
    0 0 0 6px rgba(254, 242, 242, 0.85),
    0 8px 20px rgba(220, 38, 38, 0.16);
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.deact-icon-badge:hover {
  transform: scale(1.05);
}

.deact-restricted-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: #fef2f2;
  color: #991b1b;
  padding: 4px 12px;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  margin-bottom: 0.85rem;
  border: 1px solid #fecaca;
}

.deact-restricted-tag svg {
  color: #dc2626;
}

.deact-title {
  font-size: 1.55rem !important;
  font-weight: 700 !important;
  color: #0f172a !important;
  margin: 0 0 1rem 0 !important;
  line-height: 1.3 !important;
  letter-spacing: -0.02em;
  word-break: break-word;
}

.deact-notice-box {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  background: #fff1f2;
  border: 1px solid #ffe4e6;
  border-radius: 12px;
  padding: 12px 14px;
  text-align: left;
  margin-bottom: 1.25rem;
}

.deact-notice-icon {
  flex-shrink: 0;
  stroke: #e11d48;
  margin-top: 2px;
}

.deact-message-text {
  font-size: 0.9rem !important;
  font-weight: 500 !important;
  color: #9f1239 !important;
  line-height: 1.5 !important;
  margin: 0 !important;
}

.deact-subtext {
  font-size: 0.85rem !important;
  color: #64748b !important;
  line-height: 1.55 !important;
  margin: 0 0 0.5rem 0 !important;
}

/* Password Gate Styles - Premium Look & Feel */
.page-password-gate {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 120px);
  padding: 3rem 1.5rem;
  width: 100%;
  box-sizing: border-box;
  background: 
    radial-gradient(circle at 50% 20%, rgba(37, 99, 235, 0.05) 0%, transparent 60%),
    radial-gradient(circle at 80% 80%, rgba(59, 130, 246, 0.04) 0%, transparent 50%),
    #f8fafc;
}

.password-card {
  position: relative;
  background: #ffffff;
  border-radius: 24px;
  box-shadow: 
    0 1px 3px rgba(15, 23, 42, 0.04),
    0 20px 40px -12px rgba(15, 23, 42, 0.12),
    0 0 0 1px rgba(226, 232, 240, 0.85);
  max-width: 440px;
  width: 100%;
  padding: 2.75rem 2.25rem 2.25rem;
  text-align: center;
  box-sizing: border-box;
  overflow: hidden;
  animation: gateCardEntrance 0.35s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes gateCardEntrance {
  from {
    opacity: 0;
    transform: translateY(18px) scale(0.98);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.card-accent-bar {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #1e40af 0%, #3b82f6 50%, #60a5fa 100%);
}

.lock-icon-badge-wrapper {
  display: flex;
  justify-content: center;
  margin-bottom: 1.15rem;
}

.lock-icon-badge {
  width: 68px;
  height: 68px;
  border-radius: 20px;
  background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
  color: #1d4ed8;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 
    0 0 0 6px rgba(239, 246, 255, 0.8),
    0 8px 20px rgba(37, 99, 235, 0.18);
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.lock-icon-badge:hover {
  transform: scale(1.06) rotate(4deg);
}

.restricted-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: #eff6ff;
  color: #1e40af;
  padding: 4px 12px;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  margin-bottom: 0.85rem;
  border: 1px solid #bfdbfe;
}

.restricted-tag svg {
  color: #2563eb;
}

.password-title {
  font-size: 1.6rem !important;
  font-weight: 700 !important;
  color: #0f172a !important;
  margin: 0 0 0.5rem 0 !important;
  line-height: 1.3 !important;
  letter-spacing: -0.02em;
  word-break: break-word;
}

.password-desc {
  font-size: 0.92rem !important;
  color: #64748b !important;
  margin: 0 0 1.5rem 0 !important;
  line-height: 1.55 !important;
}

.password-error-alert {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: #b91c1c;
  border-radius: 12px;
  padding: 10px 14px;
  font-size: 0.88rem;
  font-weight: 500;
  margin-bottom: 1.25rem;
  animation: shakeAlert 0.35s ease;
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.08);
}

.error-alert-icon {
  flex-shrink: 0;
  stroke: #dc2626;
}

@keyframes shakeAlert {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-6px); }
  75% { transform: translateX(6px); }
}

.password-form {
  display: flex;
  flex-direction: column;
  gap: 1.15rem;
  width: 100%;
}

.password-input-group {
  position: relative;
  width: 100%;
  display: flex;
  align-items: center;
}

.input-left-icon {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: #94a3b8;
  pointer-events: none;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.2s ease;
}

.password-input-group:focus-within .input-left-icon {
  color: #2563eb;
}

.password-field {
  width: 100%;
  height: 48px;
  padding: 0 44px 0 42px;
  font-size: 0.98rem;
  font-weight: 500;
  color: #0f172a;
  background: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 12px;
  outline: none;
  box-sizing: border-box;
  transition: border-color 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease;
}

.password-field::placeholder {
  color: #94a3b8;
  font-weight: 400;
}

.password-field:focus {
  background: #ffffff;
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.12);
}

.eye-toggle-btn {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  background: transparent;
  border: none;
  cursor: pointer;
  color: #94a3b8;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 8px;
  border-radius: 8px;
  transition: color 0.2s ease, background-color 0.2s ease;
}

.eye-toggle-btn:hover {
  color: #1e293b;
  background: #f1f5f9;
}

.password-submit-btn {
  width: 100%;
  height: 48px;
  padding: 0 1.5rem;
  font-size: 0.96rem;
  font-weight: 600;
  color: #ffffff;
  background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%);
  border: none;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.28);
  transition: all 0.2s ease;
}

.password-submit-btn:hover:not(:disabled) {
  background: linear-gradient(135deg, #1d4ed8 0%, #3b82f6 100%);
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(37, 99, 235, 0.36);
}

.password-submit-btn:active:not(:disabled) {
  transform: translateY(1px);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
}

.password-submit-btn:disabled {
  opacity: 0.75;
  cursor: not-allowed;
  transform: none;
}

.btn-inner {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.btn-spinner-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.password-spinner {
  width: 18px;
  height: 18px;
  border: 2.5px solid rgba(255, 255, 255, 0.35);
  border-top-color: #ffffff;
  border-radius: 50%;
  animation: spinGate 0.65s linear infinite;
}

@keyframes spinGate {
  to { transform: rotate(360deg); }
}

.card-footer-links {
  margin-top: 1.5rem;
  padding-top: 1.25rem;
  border-top: 1px solid #f1f5f9;
  display: flex;
  justify-content: center;
}

.back-home-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.88rem;
  font-weight: 500;
  color: #64748b;
  text-decoration: none;
  transition: color 0.2s ease, transform 0.2s ease;
}

.back-home-link:hover {
  color: #1e40af;
  transform: translateX(-2px);
}

.alert-fade-enter-active,
.alert-fade-leave-active {
  transition: all 0.2s ease;
}

.alert-fade-enter-from,
.alert-fade-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}

/* Tab Content Container & Customer Details Section */
.tab-layout {
  width: 100%;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
}

.tab-content-container {
  display: flex;
  flex-direction: column;
  width: 100%;
  min-width: 0;
  max-width: 100%;
  box-sizing: border-box;
  gap: 1.25rem;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 #f1f5f9;
}

.tab-content-container::-webkit-scrollbar {
  height: 6px;
}

.tab-content-container::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 4px;
}

.tab-content-container::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}

.tab-content-container::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.tab-customer-fullwidth-section {
  display: flex;
  flex-direction: column;
  width: 100%;
  margin-top: 1.75rem;
  padding-top: 1.5rem;
  border-top: 1px dashed #cbd5e1;
}

.section-customer-description,
.tab-customer-description-wrapper {
  display: flex;
  flex-direction: column;
  width: 100%;
}

.section-customer-description.has-top-divider,
.tab-customer-description-wrapper.has-top-divider {
  margin-top: 1.25rem;
  padding-top: 1.25rem;
  border-top: 1px dashed #cbd5e1;
}

.customer-tab-description {
  width: 100%;
  line-height: 1.65;
  color: #334155;
}

.customer-desc-html {
  width: 100%;
  font-size: 0.95rem;
}


/* Feedback Button in Price Badge */
.price-feedback-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  margin-left: 6px;
}

.price-feedback-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  cursor: pointer;
  color: #64748b;
  padding: 3px;
  border-radius: 6px;
  transition: all 0.2s ease;
}

.price-feedback-btn:hover {
  color: #f59e0b;
  background-color: rgba(245, 158, 11, 0.12);
  transform: scale(1.1);
}


.feedback-btn-count {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  box-sizing: border-box;
  min-width: 20px;
  height: 20px;
  padding: 1.5px 5px 0 5px;
  margin-left: 0.25rem;
  font-size: 0.72rem;
  font-weight: 700;
  line-height: 1;
  color: #ffffff;
  background: var(--group-title-color, #1e3a8a);
  border-radius: 9999px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
  transition: transform 0.15s ease, background-color 0.15s ease;
  cursor: pointer;
  flex-shrink: 0;
}

.feedback-btn-count:hover {
  background: var(--sub-group-title-color, #118ab2);
  transform: scale(1.1);
}

.price-feedback-btn.standalone {
  gap: 0.4rem;
  font-size: 0.8125rem;
  font-weight: 600;
  color: var(--group-title-color, #1e3a8a);
  padding: 0.35rem 0.65rem;
  background: transparent;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
}

.price-feedback-btn.standalone:hover {
  color: var(--sub-group-title-color, #118ab2);
  background-color: transparent;
  transform: none;
}

.feedback-badge-standalone {
  background: #ffffff;
  border: 1.5px solid var(--group-title-color, #d1d5db);
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
  border-radius: 9999px;
  padding: 3px 8px;
  display: inline-flex;
  align-items: center;
  transition: all 0.2s ease;
}

.feedback-badge-standalone:hover {
  border-color: var(--sub-group-title-color, #118ab2);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  transform: none;
}

.section-feedback-bottom {
  display: flex;
  justify-content: flex-end;
  margin-top: 1.25rem;
  width: 100%;
}

.attachment-feedback-bottom {
  display: flex;
  justify-content: flex-end;
  margin-top: 1.5rem;
  width: 100%;
}

.attachment-card-feedback {
  display: flex;
  justify-content: flex-end;
  padding: 0.5rem 0.75rem;
  background: #f8fafc;
  border-top: 1px solid #f1f5f9;
}

.attachment-link-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.5rem 0.85rem;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  margin-bottom: 0.5rem;
  transition: all 0.2s ease;
}

.attachment-link-container:hover {
  border-color: #cbd5e1;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.04);
}

.feedback-btn-tooltip {
  visibility: hidden;
  opacity: 0;
  position: absolute;
  bottom: 100%;
  left: 50%;
  transform: translateX(-50%);
  margin-bottom: 8px;
  background-color: #1e293b;
  color: #ffffff;
  text-align: center;
  padding: 4px 8px;
  border-radius: 6px;
  font-size: 0.75rem;
  font-weight: 600;
  white-space: nowrap;
  pointer-events: none;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  transition: opacity 0.2s, visibility 0.2s;
  z-index: 1000;
}

.feedback-btn-tooltip::after {
  content: "";
  position: absolute;
  top: 100%;
  left: 50%;
  transform: translateX(-50%);
  border-width: 4px;
  border-style: solid;
  border-color: #1e293b transparent transparent transparent;
}

.price-feedback-wrapper:hover .feedback-btn-tooltip {
  visibility: visible;
  opacity: 1;
}


.price-info-wrapper.standalone-info {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  color: #2563eb;
  font-weight: 500;
  font-size: 0.88rem;
}
.price-info-label {
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.section-customer-description {
  margin-top: 1.5rem;
  width: 100%;
}


.section-price-bottom {
  margin-right: 0 !important;
  margin-bottom: -1.25rem !important;
  margin-top: 1rem !important;
  padding-top: 0 !important;
  gap: 12px;
}
@media (max-width: 768px) {
  .section-price-bottom {
    margin-right: 0 !important;
    gap: 8px !important;
  }
}


.custom-media-video-player {
  width: 100%;
  aspect-ratio: 16 / 9;
  min-height: 360px;
  border-radius: 12px;
  display: block;
  background-color: #000;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.custom-section-body.media-only .custom-media-video-player {
  min-height: 520px;
}

.custom-pdf-container {
  width: 100%;
}

.custom-pdf-big-box {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  width: 100%;
  min-height: 340px;
  padding: 3rem 2rem;
  background: #ffffff;
  border: 1.5px solid #e2e8f0;
  border-radius: 16px;
  text-decoration: none;
  color: #1e293b;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
  box-sizing: border-box;
  cursor: pointer;
  transition: none;
}

.custom-pdf-big-box:hover {
  transform: none;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
  border-color: #cbd5e1;
}

.pdf-big-icon-wrap {
  position: relative;
  width: 84px;
  height: 84px;
  background: #fef2f2;
  border: 1.5px solid #fee2e2;
  border-radius: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1.25rem;
}

.pdf-big-icon-wrap .pdf-file-svg {
  width: 44px;
  height: 44px;
  color: #dc2626;
}

.pdf-big-icon-wrap .pdf-badge-tag {
  position: absolute;
  bottom: -6px;
  right: -6px;
  background: #dc2626;
  color: #ffffff;
  font-size: 0.72rem;
  font-weight: 800;
  letter-spacing: 0.05em;
  padding: 2px 7px;
  border-radius: 6px;
  box-shadow: 0 2px 5px rgba(220, 38, 38, 0.35);
}

.pdf-big-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 1rem 0;
  line-height: 1.4;
  max-width: 90%;
  word-break: break-word;
  text-align: center;
}

.pdf-big-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 9px 20px;
  background: #fef2f2;
  color: #dc2626;
  border: 1px solid #fecaca;
  border-radius: 8px;
  font-size: 0.92rem;
  font-weight: 600;
}

.custom-section-body.media-only .custom-pdf-container {
  max-width: 620px;
  margin: 0 auto;
}

@media (max-width: 768px) {
  .custom-media-video-player {
    min-height: 240px;
  }
  .custom-section-body.media-only .custom-media-video-player {
    min-height: 260px;
  }
  .custom-pdf-big-box {
    min-height: 250px;
    padding: 2rem 1.25rem;
  }
  .pdf-big-icon-wrap {
    width: 68px;
    height: 68px;
    border-radius: 18px;
  }
  .pdf-big-icon-wrap .pdf-file-svg {
    width: 36px;
    height: 36px;
  }
  .pdf-big-title {
    font-size: 1.05rem;
  }
}





.content-box-current {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  margin-bottom: 1.25rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
  width: 100%;
  box-sizing: border-box;
  color: #1e293b;
  line-height: 1.65;
}

.content-box-current:last-child {
  margin-bottom: 0;
}

.tab-content-container > .content-box-current {
  margin-bottom: 0;
}

.content-box-customer {
  background-color: #edf2f7;
  border: 1px solid #cbd5e1;
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  width: 100%;
  box-sizing: border-box;
  color: #1e293b;
  line-height: 1.65;
}

.custom-section-body.full-width {
  flex-direction: column;
  width: 100%;
  align-items: stretch;
}

.custom-section-body.full-width .custom-section-content {
  width: 100%;
  max-width: 100%;
  flex: 1 1 100%;
  box-sizing: border-box;
}

.custom-section-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
}

@media (max-width: 768px) {
  .custom-section-content {
    display: flex !important;
    flex-direction: column !important;
    width: 100% !important;
  }
  .content-box-current,
  .content-box-customer {
    width: 100% !important;
    max-width: 100% !important;
    display: block !important;
    box-sizing: border-box !important;
    margin-bottom: 1rem;
  }
  .content-box-customer:last-child,
  .content-box-current:last-child {
    margin-bottom: 0 !important;
  }
}


.logged-in-user-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  padding: 0.65rem 1.25rem;
  margin-bottom: 1.75rem;
  font-size: 0.9rem;
  color: #334155;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
}

.user-info-pill {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.user-role-badge {
  background: #e2e8f0;
  color: #475569;
  padding: 0.15rem 0.5rem;
  border-radius: 4px;
  font-size: 0.8rem;
  font-weight: 600;
}

.user-logout-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 0.35rem 0.85rem;
  font-size: 0.85rem;
  font-weight: 600;
  color: #dc2626;
  cursor: pointer;
  transition: all 0.2s ease;
}

.user-logout-btn:hover {
  background: #fee2e2;
  border-color: #fca5a5;
  color: #b91c1c;
}

/* --- Sticky Left Navigation Sidebar & 2-Column Layout --- */
.hns-page-container {
  max-width: 100% !important;
  width: 100% !important;
  margin: 0 auto;
  padding: 1.25rem 2rem 2.5rem 2rem !important;
  box-sizing: border-box;
}

.hns-page-body-layout {
  display: flex;
  align-items: flex-start;
  gap: 2rem;
  width: 100%;
  position: relative;
  box-sizing: border-box;
  margin-top: 1rem;
  transition: gap 0.28s cubic-bezier(0.16, 1, 0.3, 1);
}

.hns-main-sections-area {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  width: 100%;
  transition: width 0.28s cubic-bezier(0.16, 1, 0.3, 1);
}

.hns-nav-sidebar {
  position: -webkit-sticky;
  position: sticky;
  top: calc(var(--hns-top-sticky-banner-height, 0px) + 1.25rem);
  align-self: flex-start;
  width: 290px;
  min-width: 260px;
  max-width: 330px;
  flex-shrink: 0;
  max-height: calc(100vh - var(--hns-top-sticky-banner-height, 0px) - 2.5rem);
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.06);
  overflow: hidden;
  z-index: 25;
  transition: width 0.28s cubic-bezier(0.16, 1, 0.3, 1),
              min-width 0.28s cubic-bezier(0.16, 1, 0.3, 1),
              max-width 0.28s cubic-bezier(0.16, 1, 0.3, 1),
              opacity 0.2s ease,
              box-shadow 0.2s ease,
              top 0.2s ease;
}

/* Smooth collapsed state for docked desktop sidebar */
.hns-page-body-layout.sidebar-collapsed {
  gap: 0 !important;
}

.hns-page-body-layout.sidebar-collapsed .hns-nav-sidebar,
.hns-nav-sidebar.is-collapsed {
  width: 0 !important;
  min-width: 0 !important;
  max-width: 0 !important;
  padding: 0 !important;
  margin: 0 !important;
  border: none !important;
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  box-shadow: none !important;
}

.hns-page-body-layout.sidebar-collapsed .hns-main-sections-area {
  width: 100% !important;
  max-width: 100% !important;
  flex: 1 1 100% !important;
}

/* Floating button when docked sidebar is hidden */
.is-sidebar-hidden-active .hns-mobile-nav-toggle {
  display: flex !important;
}


.hns-sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.9rem 1.1rem;
  background: #f8fafc;
  border-bottom: 1px solid #e2e8f0;
}

.hns-sidebar-title-wrap {
  display: flex;
  align-items: center;
  gap: 0.55rem;
}

.hns-sidebar-icon {
  color: var(--group-title-color, #1e3a8a);
  flex-shrink: 0;
}

.hns-sidebar-title {
  margin: 0;
  font-size: 0.95rem;
  font-weight: 700;
  color: #000000;
  letter-spacing: -0.01em;
}

.hns-sidebar-actions {
  display: flex;
  align-items: center;
  gap: 0.35rem;
}

.hns-sidebar-action-btn,
.hns-sidebar-close-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 6px;
  border: 1px solid #cbd5e1;
  background: #ffffff;
  color: #475569;
  cursor: pointer;
  transition: all 0.15s ease;
  font-size: 0.85rem;
}

.hns-sidebar-action-btn:hover,
.hns-sidebar-close-btn:hover {
  background: #f1f5f9;
  color: #0f172a;
  border-color: #94a3b8;
}

.hns-sidebar-logout-btn {
  color: #dc2626 !important;
}

.hns-sidebar-logout-btn:hover {
  background: #fee2e2 !important;
  color: #b91c1c !important;
  border-color: #fca5a5 !important;
}

.hns-sidebar-search-box {
  display: flex;
  align-items: center;
  position: relative;
  padding: 0.6rem 0.85rem;
  background: #ffffff;
  border-bottom: 1px solid #f1f5f9;
}

.hns-search-icon {
  position: absolute;
  left: 1.35rem;
  color: #94a3b8;
  pointer-events: none;
}

.hns-sidebar-search-input {
  width: 100%;
  padding: 0.45rem 1.6rem 0.45rem 1.85rem;
  font-size: 0.82rem;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  background: #f8fafc;
  color: #1e293b;
  outline: none;
  transition: all 0.15s ease;
}

.hns-sidebar-search-input:focus {
  border-color: var(--sub-group-title-color, #118ab2);
  background: #ffffff;
  box-shadow: 0 0 0 2px rgba(17, 138, 178, 0.15);
}

.hns-clear-search-btn {
  position: absolute;
  right: 1.25rem;
  background: transparent;
  border: none;
  color: #94a3b8;
  cursor: pointer;
  font-size: 0.8rem;
  padding: 2px 4px;
}

.hns-sidebar-list {
  flex: 1;
  overflow-y: auto;
  padding: 0.65rem 0.55rem;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  scroll-behavior: smooth;
}

.hns-sidebar-list::-webkit-scrollbar {
  width: 5px;
}
.hns-sidebar-list::-webkit-scrollbar-track {
  background: transparent;
}
.hns-sidebar-list::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}
.hns-sidebar-list::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.hns-nav-parent-group {
  display: flex;
  flex-direction: column;
  border-radius: 8px;
  transition: background 0.15s ease;
  margin-bottom: 0.25rem;
}

.hns-nav-parent-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  border-radius: 8px;
  padding: 0.45rem 0.6rem;
  cursor: pointer;
  background: transparent;
  border: none;
  text-align: left;
  transition: all 0.15s ease;
  gap: 0.35rem;
}

.hns-nav-parent-row:hover {
  background: #f1f5f9;
}

.hns-nav-parent-row.is-active {
  background: #f0fdfa;
}

.hns-nav-parent-row.is-scrolled-active {
  background: #e0f2fe;
}

.hns-nav-parent-clickable {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  flex: 1;
  min-width: 0;
  cursor: pointer;
}

.hns-nav-parent-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 22px;
  height: 22px;
  padding: 0 4px;
  border-radius: 6px;
  background: var(--group-title-color, #1e3a8a);
  color: #ffffff;
  font-size: 0.74rem;
  font-weight: 700;
  flex-shrink: 0;
}

.hns-nav-parent-title {
  font-size: 0.84rem;
  font-weight: 700;
  color: #000000;
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  letter-spacing: -0.01em;
}

.hns-nav-toggle-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 4px;
  border: none;
  background: transparent;
  color: #64748b;
  cursor: pointer;
  flex-shrink: 0;
  transition: all 0.15s ease;
}

.hns-nav-toggle-btn:hover {
  background: #e2e8f0;
  color: #0f172a;
}

.hns-nav-chevron {
  transition: transform 0.2s ease;
}

.hns-nav-chevron.is-open {
  transform: rotate(180deg);
}

.hns-nav-children-list {
  display: flex;
  flex-direction: column;
  padding-left: 1.15rem;
  margin-left: 0.8rem;
  border-left: 2px solid #e2e8f0;
  gap: 0.2rem;
  margin-top: 0.25rem;
  margin-bottom: 0.35rem;
}

.hns-nav-child-btn {
  display: flex;
  align-items: center;
  width: 100%;
  padding: 0.4rem 0.55rem;
  border-radius: 6px;
  background: transparent;
  border: none;
  cursor: pointer;
  text-align: left;
  font-size: 0.8rem;
  color: #000000;
  transition: all 0.15s ease;
  gap: 0.45rem;
}

.hns-nav-child-btn:hover {
  background: #f8fafc;
  color: #000000;
  transform: translateX(2px);
}

.hns-nav-child-btn.is-active {
  background: #f0f9ff;
  background: color-mix(in srgb, var(--sub-group-title-color, #118ab2) 14%, #ffffff);
  color: #000000;
  font-weight: 600;
  box-shadow: inset 3px 0 0 var(--sub-group-title-color, #118ab2);
}

.hns-nav-child-btn:hover:not(.is-active) {
  color: var(--group-title-color, #1e3a8a);
}

.hns-nav-child-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 28px;
  height: 18px;
  padding: 0 4px;
  border-radius: 4px;
  background: #e2e8f0;
  color: #334155;
  font-size: 0.72rem;
  font-weight: 600;
  flex-shrink: 0;
}

.hns-nav-child-btn.is-active .hns-nav-child-num {
  background: var(--sub-group-title-color, #118ab2);
  color: #ffffff;
}

.hns-nav-child-title {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  color: #000000;
}

.hns-sidebar-empty {
  padding: 1.5rem 0.8rem;
  text-align: center;
  font-size: 0.82rem;
  color: #94a3b8;
}

/* Header & Subtitle Number Badges */
.header-number-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.22);
  color: #ffffff;
  padding: 0.15rem 0.6rem;
  border-radius: 6px;
  font-size: 0.9em;
  font-weight: 700;
  margin-right: 0.65rem;
  vertical-align: middle;
}

.header-sub-number-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.25);
  color: #ffffff;
  padding: 0.1rem 0.5rem;
  border-radius: 4px;
  font-size: 0.88em;
  font-weight: 700;
  margin-right: 0.5rem;
  vertical-align: middle;
}

.tab-number-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.08);
  padding: 0.05rem 0.35rem;
  border-radius: 4px;
  font-size: 0.8em;
  font-weight: 700;
  margin-right: 0.4rem;
}

.section-nav-link.active .tab-number-pill,
.sidebar-nav-link.active .tab-number-pill {
  background: rgba(255, 255, 255, 0.3);
  color: #ffffff;
}

/* Scroll target highlight effect */
.custom-section-title,
.custom-section,
.tab-group-section,
.attachment-section-container,
.attachment-column,
.attachment-general-links {
  scroll-margin-top: calc(var(--hns-top-sticky-banner-height, 0px) + 30px);
}




/* Page Header Media Banner */
.hns-page-header-banner {
  width: 100%;
  margin: 0 0 1.5rem 0;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  background: #000000;
}

.hns-page-header-img {
  width: 100%;
  /* height: 250px;
  min-height: 250px; */
  max-height: 440px;
  object-fit: cover;
  object-position: center;
  display: block;
}

@media (max-width: 768px) {
  .hns-page-container {
    padding: 1rem 0.75rem 2rem 0.75rem !important;
  }
  .hns-sticky-page-title-banner {
    top: 0.5rem;
    padding: 0.85rem 0.75rem;
    font-size: 1.2rem;
    margin-bottom: 1rem;
  }
  .hns-page-header-banner {
    margin-bottom: 1rem;
    border-radius: 10px;
  }
  .hns-page-header-img {
    height: 200px !important;
    object-fit: cover;
    object-position: center;
  }
}

.hns-page-header-video-wrap {
  position: relative;
  width: 100%;
  padding-bottom: 56.25%;
  height: 0;
  overflow: hidden;
  background: #000000;
}

.hns-page-header-iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border: 0;
}

.hns-page-header-video {
  width: 100%;
  max-height: 480px;
  display: block;
  background: #000000;
}

/* Floating Navigation Toggle Button (Hidden by default on desktop) */
.hns-mobile-nav-toggle {
  position: fixed !important;
  bottom: 24px !important;
  left: 24px !important;
  z-index: 1030 !important;
  display: none !important;
  align-items: center;
  gap: 0.55rem;
  padding: 0.65rem 1.15rem;
  border-radius: 30px;
  background: var(--group-title-color, #1e3a8a);
  color: #ffffff;
  border: none !important;
  outline: none !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.22);
  font-size: 0.86rem;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.hns-mobile-nav-toggle:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 24px rgba(0, 0, 0, 0.35);
}

.mobile-drawer-active .hns-mobile-nav-toggle {
  display: none !important;
}

/* Close button hidden in docked desktop sidebar mode */
.hns-sidebar-close-btn {
  display: none !important;
}

.hns-mobile-drawer-backdrop {
  display: none;
}

/* 1. Mobile Screen (< 768px): Always drawer type */
@media (max-width: 768px) {
  .hns-page-body-layout {
    display: block !important;
    width: 100% !important;
  }

  .hns-mobile-nav-toggle {
    display: flex !important;
  }

  .hns-sidebar-close-btn {
    display: flex !important;
  }

  .hns-nav-sidebar {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 320px !important;
    max-width: 85vw !important;
    height: 100vh !important;
    max-height: 100vh !important;
    background: #ffffff !important;
    border-radius: 0 16px 16px 0 !important;
    box-shadow: 4px 0 28px rgba(0, 0, 0, 0.22) !important;
    z-index: 1050 !important;
    display: flex !important;
    flex-direction: column !important;
    transform: translateX(-105%) !important;
    transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
    border: 1px solid #e2e8f0 !important;
    border-left: none !important;
  }

  .mobile-drawer-active .hns-nav-sidebar {
    transform: translateX(0) !important;
  }

  .mobile-drawer-active .hns-mobile-drawer-backdrop {
    display: block !important;
    position: fixed !important;
    inset: 0 !important;
    background: rgba(0, 0, 0, 0.45) !important;
    backdrop-filter: blur(2px) !important;
    z-index: 1040 !important;
  }
}


/* Remove all focus/click borders on navigation items */
.hns-nav-child-btn,
.hns-nav-child-btn:focus,
.hns-nav-child-btn:focus-visible,
.hns-nav-parent-row,
.hns-nav-parent-row:focus,
.hns-nav-parent-row:focus-visible,
.hns-nav-parent-clickable,
.hns-nav-parent-clickable:focus,
.hns-nav-parent-clickable:focus-visible,
.hns-nav-toggle-btn,
.hns-nav-toggle-btn:focus,
.hns-nav-toggle-btn:focus-visible,
.hns-sidebar-action-btn,
.hns-sidebar-action-btn:focus,
.hns-sidebar-action-btn:focus-visible,
.hns-sidebar-close-btn,
.hns-sidebar-close-btn:focus,
.hns-sidebar-close-btn:focus-visible {
  outline: none !important;
  border: none !important;
}

.hns-nav-child-btn.is-active {
  border: none !important;
  outline: none !important;
}

</style>

<style>
.expandable-extra-actions .price-info-wrapper.standalone-info,
.price-info-wrapper.standalone-info {
  position: relative;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  border-radius: 0 !important;
  width: auto !important;
  height: auto !important;
  padding: 0 !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: #2563eb;
  transition: color 0.15s ease, transform 0.15s ease;
}

.expandable-extra-actions .price-info-wrapper.standalone-info:hover,
.price-info-wrapper.standalone-info:hover {
  background: transparent !important;
  border-color: transparent !important;
  color: #1d4ed8;
  transform: scale(1.15);
}

.expandable-extra-actions .price-info-icon,
.price-info-wrapper.standalone-info .price-info-icon {
  width: 17px;
  height: 17px;
  color: #2563eb;
  transition: color 0.15s ease;
}

.expandable-extra-actions .price-info-wrapper.standalone-info:hover .price-info-icon,
.price-info-wrapper.standalone-info:hover .price-info-icon {
  color: #1d4ed8;
}

.expandable-extra-actions .price-info-tooltip,
.price-info-wrapper.standalone-info .price-info-tooltip {
  top: auto;
  bottom: calc(100% + 8px);
  right: 0;
  left: auto;
  margin: 0;
  max-width: min(260px, calc(100vw - 48px));
  width: max-content;
  white-space: normal;
  word-break: break-word;
  overflow-wrap: break-word;
  box-sizing: border-box;
}

.expandable-extra-actions .price-info-tooltip::after,
.price-info-wrapper.standalone-info .price-info-tooltip::after {
  top: 100%;
  bottom: auto;
  right: 8px;
  left: auto;
  border-color: #ffffff transparent transparent transparent;
}

.expandable-extra-actions .price-info-tooltip::before,
.price-info-wrapper.standalone-info .price-info-tooltip::before {
  top: 100%;
  bottom: auto;
  right: 7px;
  left: auto;
  border-color: #e2e8f0 transparent transparent transparent;
}


/* ==========================================================================
   PREMIUM USER ACCOUNT DROPDOWN (HEADER & FALLBACK)
   ========================================================================== */

.user-account-dropdown-wrapper {
  position: relative;
  display: inline-flex;
  align-items: center;
}

/* Round User Avatar Trigger Button */
.user-round-avatar-btn {
  position: relative;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.28) 0%, rgba(255, 255, 255, 0.14) 100%);
  border: 1.5px solid rgba(255, 255, 255, 0.5);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  color: #ffffff;
  cursor: pointer;
  padding: 0;
  margin: 0;
  outline: none;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.16), inset 0 1px 1px rgba(255, 255, 255, 0.4);
  transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1);
}

.user-round-avatar-btn:hover {
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.38) 0%, rgba(255, 255, 255, 0.22) 100%);
  border-color: #ffffff;
  transform: translateY(-1px) scale(1.05);
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.22), inset 0 1px 1px rgba(255, 255, 255, 0.6);
}

.user-round-avatar-btn.is-active {
  background: #ffffff;
  color: #1e3a8a;
  border-color: #ffffff;
  transform: translateY(0) scale(1.02);
  box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.35), 0 8px 24px rgba(0, 0, 0, 0.25);
}

.avatar-icon-circle {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
}

.avatar-online-dot {
  position: absolute;
  bottom: 0px;
  right: 0px;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #22c55e;
  border: 2px solid #1e3a8a;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
}

.user-round-avatar-btn.fallback-avatar-btn {
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  color: #1e3a8a;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
}

.user-round-avatar-btn.fallback-avatar-btn:hover,
.user-round-avatar-btn.fallback-avatar-btn.is-active {
  background: #eff6ff;
  border-color: #3b82f6;
  color: #1d4ed8;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15);
}

.user-round-avatar-btn.fallback-avatar-btn .avatar-online-dot {
  border-color: #ffffff;
}

/* Floating Dropdown Card */
.user-account-dropdown-menu {
  position: absolute;
  top: calc(100% + 14px);
  right: 0;
  width: 270px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 16px;
  box-shadow: 0 20px 45px -10px rgba(15, 23, 42, 0.22), 0 4px 16px -4px rgba(15, 23, 42, 0.08);
  padding: 10px;
  z-index: 1050;
  display: flex;
  flex-direction: column;
  gap: 2px;
  color: #1e293b;
  text-align: left;
  box-sizing: border-box;
}

/* Dropdown Caret Arrow */
.dropdown-caret-arrow {
  position: absolute;
  top: -7px;
  right: 14px;
  width: 12px;
  height: 12px;
  background: #f8fafc;
  border-left: 1px solid #e2e8f0;
  border-top: 1px solid #e2e8f0;
  transform: rotate(45deg);
  z-index: 1;
}

/* 1. User Header Card */
.dropdown-user-card {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  margin-bottom: 4px;
}

.dropdown-card-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 3px 8px rgba(37, 99, 235, 0.35);
}

.dropdown-card-text {
  display: flex;
  flex-direction: column;
  min-width: 0;
  flex: 1;
}

.dropdown-card-status {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 10.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #059669;
}

.status-green-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #10b981;
  display: inline-block;
  box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2);
}

.dropdown-card-username {
  font-size: 14.5px;
  font-weight: 700;
  color: #0f172a;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  margin-top: 1px;
}

.dropdown-menu-divider {
  height: 1px;
  background: #f1f5f9;
  margin: 4px 6px;
}

/* 2 & 3. Menu Item Rows */
.dropdown-menu-item-row {
  width: 100%;
  border: none;
  background: transparent;
  padding: 11px 14px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  gap: 14px;
  cursor: pointer;
  text-align: left;
  transition: all 0.16s cubic-bezier(0.16, 1, 0.3, 1);
  box-sizing: border-box;
  font-family: inherit;
  outline: none;
}

.item-icon-circle {
  width: 40px;
  height: 40px;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: all 0.16s ease;
}

.item-icon-circle.feedback-icon {
  background: #eff6ff;
  color: #2563eb;
}

.item-icon-circle.logout-icon {
  background: #fef2f2;
  color: #ef4444;
}

.item-headline {
  font-size: 15.5px;
  font-weight: 600;
  color: #1e293b;
  flex: 1;
  min-width: 0;
  line-height: 1.25;
}

.item-chevron {
  color: #cbd5e1;
  flex-shrink: 0;
  transition: transform 0.16s ease, color 0.16s ease;
}

/* Hover States */
.dropdown-menu-item-row.feedback-row:hover {
  background: #f8fafc;
  transform: translateX(2px);
}

.dropdown-menu-item-row.feedback-row:hover .item-icon-circle.feedback-icon {
  background: #dbeafe;
  color: #1d4ed8;
  transform: scale(1.05);
}

.dropdown-menu-item-row.feedback-row:hover .item-headline {
  color: #1d4ed8;
}

.dropdown-menu-item-row.feedback-row:hover .item-chevron {
  color: #3b82f6;
  transform: translateX(2px);
}

.dropdown-menu-item-row.logout-row:hover {
  background: #fef2f2;
  transform: translateX(2px);
}

.dropdown-menu-item-row.logout-row:hover .item-icon-circle.logout-icon {
  background: #fee2e2;
  color: #dc2626;
  transform: scale(1.05);
}

.dropdown-menu-item-row.logout-row .item-headline.logout-text {
  color: #dc2626;
}

.dropdown-menu-item-row.logout-row:hover .item-chevron.logout-chevron {
  color: #ef4444;
  transform: translateX(2px);
}

/* Pop Animation */
.user-dropdown-pop-enter-active,
.user-dropdown-pop-leave-active {
  transition: opacity 0.18s cubic-bezier(0.16, 1, 0.3, 1), transform 0.18s cubic-bezier(0.16, 1, 0.3, 1);
  transform-origin: top right;
}

.user-dropdown-pop-enter-from,
.user-dropdown-pop-leave-to {
  opacity: 0;
  transform: scale(0.92) translateY(-8px);
}

/* Responsive Dropdown for Mobile */
@media (max-width: 600px) {
  .user-round-avatar-btn {
    width: 38px;
    height: 38px;
  }

  .user-account-dropdown-menu {
    width: min(265px, calc(100vw - 20px)) !important;
    max-width: calc(100vw - 20px) !important;
    right: -2px !important;
    left: auto !important;
    top: calc(100% + 10px) !important;
    padding: 8px !important;
    border-radius: 14px !important;
  }

  .dropdown-caret-arrow {
    right: 15px !important;
  }

  .dropdown-user-card {
    padding: 10px 12px !important;
    gap: 10px !important;
  }

  .dropdown-card-avatar {
    width: 36px !important;
    height: 36px !important;
  }

  .dropdown-card-username {
    font-size: 14px !important;
  }

  .dropdown-menu-item-row {
    padding: 10px 12px !important;
    gap: 12px !important;
  }

  .item-icon-circle {
    width: 36px !important;
    height: 36px !important;
    border-radius: 9px !important;
  }

  .item-headline {
    font-size: 14.5px !important;
  }
}

</style>
