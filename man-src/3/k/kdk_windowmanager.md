---
title: "kdk_WindowManager(3)"
name: "kdk_windowmanager"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_windowmanager/"
description: "kdk::WindowManager – 通常用于对窗口的一些操作"
---

<p>kdk::WindowManager – 通常用于对窗口的一些操作</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;windowmanager.h&gt;</code></pre><p>Inherits QObject.</p><h3>Signals</h3><p>void windowAdded (const WindowId &amp;windowId) 窗口添加信号 void windowRemoved (const WindowId &amp;windowId) 窗口删除信号 void activeWindowChanged (const WindowId &amp;wid) 活动窗口改变信号 void windowChanged (const WindowId &amp;wid) 窗口改变信号 void currentDesktopChanged () 当前桌面改变信号 void isShowingDesktopChanged () 桌面显示状态变化信号 void titleChanged (const WindowId &amp;wid) 窗口标题改变信号 void iconChanged (const WindowId &amp;wid) 窗口图标改变信号 void activeChanged (const WindowId &amp;wid) 窗口活动状态改变信号 void fullscreenChanged (const WindowId &amp;wid) 窗口全屏状态改变信号 void keepAboveChanged (const WindowId &amp;wid) 窗口置顶状态改变信号 void minimizedChanged (const WindowId &amp;wid) 窗口最小化状态改变信号 void maximizedChanged (const WindowId &amp;wid) 窗口最大化状态改变信号 void onAllDesktopsChanged (const WindowId &amp;wid) onAllDesktopsChanged void demandsAttentionChanged (const WindowId &amp;wid) demandsAttention状态改变信号 void skipTaskbarChanged (const WindowId &amp;wid) 跳过任务栏状态改变信号 void skipSwitcherChanged (const WindowId &amp;wid) 跳过窗口选择器状态改变信号 void geometryChanged (const WindowId &amp;wid) 窗口位置改变信号 void outputInfoChanged (OutputInfo *) 屏幕信息改变信号</p><h3>Static Public Member Functions</h3><p>static WindowManager * self () self static WindowInfo getwindowInfo (const WindowId &amp;windowId) 获取窗口信息 static WindowId currentActiveWindow () 获取当前活动窗口 static void keepWindowAbove (const WindowId &amp;windowId) 置顶窗口 static QString getWindowTitle (const WindowId &amp;windowId) 获取窗口标题 static QIcon getWindowIcon (const WindowId &amp;windowId) 获取窗口图标 static QString getWindowGroup (const WindowId &amp;windowId) 获取窗口所在组的组名 static void closeWindow (const WindowId &amp;windowId) 关闭窗口 static void activateWindow (const WindowId &amp;windowId) 激活窗口 static void maximizeWindow (const WindowId &amp;windowId) 最大化窗口 static void minimizeWindow (const WindowId &amp;windowId) 最小化窗口 static quint32 getPid (const WindowId &amp;windowId) 获取窗口进程pid static void showDesktop () 显示当前桌面 static void hideDesktop () 取消显示当前桌面 static QString currentDesktop () 获取当前桌面的名称 static QList&lt; WindowId &gt; windows () 获取当前窗口列表 static NET::WindowType getWindowType (const WindowId &amp;windowId) 获取窗口类型，仅适用于X环境下，wayland下统一返回normal static void setGeometry (QWindow *window, const QRect &amp;rect) 设置窗口位置 static void setSkipTaskBar (QWindow *window, bool skip) 设置是否跳过任务栏 static void setSkipSwitcher (QWindow *window, bool skip) 设置是否跳过窗口选择 static bool skipTaskBar (const WindowId &amp;windowId) 判断窗体是否跳过任务栏 static bool skipSwitcher (const WindowId &amp;windowId) 判断窗体是否跳过窗口选择 static bool isShowingDesktop () 判断桌面是否处于显示状态 static void setOnAllDesktops (const WindowId &amp;windowId) 设置窗口在所有桌面中显示 static bool isOnAllDesktops (const WindowId &amp;windowId) 判断窗口在所有桌面中显示 static bool isOnCurrentDesktop (const WindowId &amp;id) 判断窗口是否在当前桌面 static bool isOnDesktop (const WindowId &amp;id, int desktop) 判断窗口是否在指定桌面 static void setPanelTakefocus (QWindow *window, bool flag) 设置panel属性窗体是否获取焦点，仅wayland环境下生效 static void demandAttention (const WindowId &amp;wid) 发送demandAttention状态 static QString getProcessName (const WindowId &amp;windowId) 获取窗口所属的进程名称 static void setWindowRadius (QWindow *window, int radius) setWindowRadius static void activateWindow (QWindow *window1, QWindow *window2) activateWindow static QRect windowGeometry (const WindowId &amp;windowId) windowGeometry static void setPanelAutoHide (QWindow *window, bool autoHide) setPanelAutoHide static void setGrabKeyboard (QWindow *window, bool grabKeyboard) setGrabKeyboard static void setWindowLayer (QWindow *window, WindowLayer layer) setWindowLayer static WindowLayer windowLayer (QWindow *window) windowLayer static void setHighlight (const WindowId &amp;wid, bool highlight) setHighlight static bool isHightlight (const WindowId &amp;wid) isHightlight static void setOpenUnderCursor (QWindow *window) setOpenUnderCursor static void setOpenUnderCursor (QWindow *window, int x, int y) setOpenUnderCursor static void setIconName (QWindow *window, const QString &amp;iconName) setIconName static QString currentSeatName () currentSeatName static QString currentOutputName () currentOutputName static QList&lt; OutputInfo * &gt; outputsInfo () outputsInfo static QList&lt; WindowId &gt; getWindowIdByPid (quint32 pid) getWindowIdByPid static QList&lt; WindowId &gt; getWindowIdByTtile (const QString &amp;title) getWindowIdByTtile</p><h2>Detailed Description</h2>
<p>通常用于对窗口的一些操作</p>

<p><b>Since</b></p>
<p>1.2.0</p> <h2>Member Function Documentation</h2> <h3>static void kdk::WindowManager::activateWindow (const WindowId &amp; windowId) [static]<b></b></h3>
<p>激活窗口</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>static void kdk::WindowManager::activateWindow (QWindow * window1, QWindow * window2) [static]<i></i></h3>
<p>activateWindow</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window1</i>
<br/>
<i>window2</i></p> <h3>void kdk::WindowManager::activeChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口活动状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::activeWindowChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>活动窗口改变信号</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static void kdk::WindowManager::closeWindow (const WindowId &amp; windowId) [static]<i></i></h3>
<p>关闭窗口</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>static WindowId kdk::WindowManager::currentActiveWindow () [static]<i></i></h3>
<p>获取当前活动窗口</p>
<p><b>Returns</b></p>  <h3>static QString kdk::WindowManager::currentDesktop () [static]<b></b></h3>
<p>获取当前桌面的名称</p>
<p><b>Returns</b></p>  <h3>void kdk::WindowManager::currentDesktopChanged () [signal]<b></b></h3>
<p>当前桌面改变信号</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static QString kdk::WindowManager::currentOutputName () [static]<i></i></h3>
<p>currentOutputName</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Returns</b></p>
 <h3>static QString kdk::WindowManager::currentSeatName () [static]<b></b></h3>
<p>currentSeatName</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Returns</b></p>
 <h3>static void kdk::WindowManager::demandAttention (const WindowId &amp; wid) [static]<b></b></h3>
<p>发送demandAttention状态</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::demandsAttentionChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>demandsAttention状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::fullscreenChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口全屏状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::geometryChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口位置改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static quint32 kdk::WindowManager::getPid (const WindowId &amp; windowId) [static]<i></i></h3>
<p>获取窗口进程pid</p>
<p><b>Returns</b></p>  <h3>static QString kdk::WindowManager::getProcessName (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口所属的进程名称</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static QString kdk::WindowManager::getWindowGroup (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口所在组的组名</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static QIcon kdk::WindowManager::getWindowIcon (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口图标</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static QList&lt; WindowId &gt; kdk::WindowManager::getWindowIdByPid (quint32 pid) [static]<b></b></h3>
<p>getWindowIdByPid</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Returns</b></p>
 <h3>static QList&lt; WindowId &gt; kdk::WindowManager::getWindowIdByTtile (const QString &amp; title) [static]<b></b></h3>
<p>getWindowIdByTtile</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Returns</b></p>
 <h3>static WindowInfo kdk::WindowManager::getwindowInfo (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口信息</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static QString kdk::WindowManager::getWindowTitle (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口标题</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static NET::WindowType kdk::WindowManager::getWindowType (const WindowId &amp; windowId) [static]<b></b></h3>
<p>获取窗口类型，仅适用于X环境下，wayland下统一返回normal</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::WindowManager::iconChanged (const WindowId &amp; wid) [signal]<b></b></h3>
<p>窗口图标改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static bool kdk::WindowManager::isHightlight (const WindowId &amp; wid) [static]<i></i></h3>
<p>isHightlight</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static bool kdk::WindowManager::isOnAllDesktops (const WindowId &amp; windowId) [static]<i></i></h3>
<p>判断窗口在所有桌面中显示</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static bool kdk::WindowManager::isOnCurrentDesktop (const WindowId &amp; id) [static]<b></b></h3>
<p>判断窗口是否在当前桌面</p>
<p><b>Parameters</b></p>
<p><i>窗口id</i></p>
<p><b>Since</b></p>
<p>2.1.1.0</p>
<p><b>Returns</b></p>
 <h3>static bool kdk::WindowManager::isOnDesktop (const WindowId &amp; id, int desktop) [static]<b></b></h3>
<p>判断窗口是否在指定桌面</p>
<p><b>Parameters</b></p>
<p><i>窗口id</i>
<br/>
<i>桌面id</i></p>
<p><b>Since</b></p>
<p>2.1.1.0</p>
<p><b>Returns</b></p>
 <h3>static bool kdk::WindowManager::isShowingDesktop () [static]<b></b></h3>
<p>判断桌面是否处于显示状态</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Returns</b></p>
 <h3>void kdk::WindowManager::keepAboveChanged (const WindowId &amp; wid) [signal]<b></b></h3>
<p>窗口置顶状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static void kdk::WindowManager::keepWindowAbove (const WindowId &amp; windowId) [static]<i></i></h3>
<p>置顶窗口</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>void kdk::WindowManager::maximizedChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口最大化状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static void kdk::WindowManager::maximizeWindow (const WindowId &amp; windowId) [static]<i></i></h3>
<p>最大化窗口</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>void kdk::WindowManager::minimizedChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口最小化状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static void kdk::WindowManager::minimizeWindow (const WindowId &amp; windowId) [static]<i></i></h3>
<p>最小化窗口</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>void kdk::WindowManager::onAllDesktopsChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>onAllDesktopsChanged</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::outputInfoChanged (OutputInfo *) [signal]<i></i></h3>
<p>屏幕信息改变信号</p>
<p><b>Since</b></p>
<p>2.5.1.0</p> <h3>static QList&lt; OutputInfo * &gt; kdk::WindowManager::outputsInfo () [static]<b></b></h3>
<p>outputsInfo</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Returns</b></p>
 <h3>static <b>WindowManager</b> * kdk::WindowManager::self () [static]<b></b></h3>
<p>self</p>
<p><b>Returns</b></p>  <h3>static void kdk::WindowManager::setGeometry (QWindow * window, const QRect &amp; rect) [static]<b></b></h3>
<p>设置窗口位置</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>rect</i></p> <h3>static void kdk::WindowManager::setGrabKeyboard (QWindow * window, bool grabKeyboard) [static]<i></i></h3>
<p>setGrabKeyboard</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>grabKeyboard</i></p> <h3>static void kdk::WindowManager::setHighlight (const WindowId &amp; wid, bool highlight) [static]<i></i></h3>
<p>setHighlight</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i>
<br/>
<i>highlight</i></p> <h3>static void kdk::WindowManager::setIconName (QWindow * window, const QString &amp; iconName) [static]<i></i></h3>
<p>setIconName</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>iconName</i></p> <h3>static void kdk::WindowManager::setOnAllDesktops (const WindowId &amp; windowId) [static]<i></i></h3>
<p>设置窗口在所有桌面中显示</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static void kdk::WindowManager::setOpenUnderCursor (QWindow * window) [static]<i></i></h3>
<p>setOpenUnderCursor</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i></p> <h3>static void kdk::WindowManager::setOpenUnderCursor (QWindow * window, int x, int y) [static]<i></i></h3>
<p>setOpenUnderCursor</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>x</i>
<br/>
<i>y</i></p> <h3>static void kdk::WindowManager::setPanelAutoHide (QWindow * window, bool autoHide) [static]<i></i></h3>
<p>setPanelAutoHide</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>autoHide</i></p> <h3>static void kdk::WindowManager::setPanelTakefocus (QWindow * window, bool flag) [static]<i></i></h3>
<p>设置panel属性窗体是否获取焦点，仅wayland环境下生效</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>flag</i></p> <h3>static void kdk::WindowManager::setSkipSwitcher (QWindow * window, bool skip) [static]<i></i></h3>
<p>设置是否跳过窗口选择</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>skip</i></p> <h3>static void kdk::WindowManager::setSkipTaskBar (QWindow * window, bool skip) [static]<i></i></h3>
<p>设置是否跳过任务栏</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>skip</i></p> <h3>static void kdk::WindowManager::setWindowLayer (QWindow * window, WindowLayer layer) [static]<i></i></h3>
<p>setWindowLayer</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>layer</i></p> <h3>static void kdk::WindowManager::setWindowRadius (QWindow * window, int radius) [static]<i></i></h3>
<p>setWindowRadius</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i>
<br/>
<i>radius</i></p> <h3>static bool kdk::WindowManager::skipSwitcher (const WindowId &amp; windowId) [static]<i></i></h3>
<p>判断窗体是否跳过窗口选择</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::WindowManager::skipSwitcherChanged (const WindowId &amp; wid) [signal]<b></b></h3>
<p>跳过窗口选择器状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static bool kdk::WindowManager::skipTaskBar (const WindowId &amp; windowId) [static]<i></i></h3>
<p>判断窗体是否跳过任务栏</p>
<p><b>Since</b></p>
<p>2.0.2.1</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::WindowManager::skipTaskbarChanged (const WindowId &amp; wid) [signal]<b></b></h3>
<p>跳过任务栏状态改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::titleChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口标题改变信号</p>
<p><b>Since</b></p>
<p>2.3.1.0</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>void kdk::WindowManager::windowAdded (const WindowId &amp; windowId) [signal]<i></i></h3>
<p>窗口添加信号</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>void kdk::WindowManager::windowChanged (const WindowId &amp; wid) [signal]<i></i></h3>
<p>窗口改变信号</p>
<p><b>Parameters</b></p>
<p><i>wid</i></p> <h3>static QRect kdk::WindowManager::windowGeometry (const WindowId &amp; windowId) [static]<i></i></h3>
<p>windowGeometry</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p>
<p><b>Returns</b></p>
 <h3>static WindowLayer kdk::WindowManager::windowLayer (QWindow * window) [static]<b></b></h3>
<p>windowLayer</p>
<p><b>Since</b></p>
<p>2.5.1.0</p>
<p><b>Parameters</b></p>
<p><i>window</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::WindowManager::windowRemoved (const WindowId &amp; windowId) [signal]<b></b></h3>
<p>窗口删除信号</p>
<p><b>Parameters</b></p>
<p><i>windowId</i></p> <h3>static QList&lt; WindowId &gt; kdk::WindowManager::windows () [static]<i></i></h3>
<p>获取当前窗口列表</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
