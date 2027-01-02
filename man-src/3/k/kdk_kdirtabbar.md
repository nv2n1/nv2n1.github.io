---
title: "kdk_KDirTabBar(3)"
name: "kdk_kdirtabbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kdirtabbar/"
description: "kdk::KDirTabBar – 目录层级控件"
---

<p>kdk::KDirTabBar – 目录层级控件</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kdirtabbar.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void tabBarClicked (const QString uri)</code></pre><h3>Public Member Functions</h3><p>KDirTabBar (QWidget *parent=nullptr) void setCurrentPath (const QString Dirpath) 设置目标路径 QString currentPath () const 获取目标路径 void setVisibleDepth (const int depth) 设置tabbar显示个数 int visibleDepth () 获取tabbar显示个数 void setIcon (int index, const QIcon &amp;icon) 设置图标 QIcon icon (int index) 获取图标 void setRootPath (const QString targetPath) 设置Root QString RootPath () 获取Root路径 void setTextLength (int length) 设置按钮显示字体长度 int textLength () 返回字体显示长度 QList&lt; QToolButton * &gt; buttons () 返回button列表</p><h2>Detailed Description</h2>
<p>目录层级控件</p>

<p><b>Since</b></p>
<p>2.5.2.0</p> <h2>Member Function Documentation</h2> <h3>QList&lt; QToolButton * &gt; kdk::KDirTabBar::buttons ()</h3>
<p>返回button列表</p>
<p><b>Returns</b></p>  <h3>QString kdk::KDirTabBar::currentPath () const</h3>
<p>获取目标路径</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>QIcon kdk::KDirTabBar::icon (int index)</h3>
<p>获取图标</p>
<p><b>Returns</b></p>
<p>QIcon</p> <h3>QString kdk::KDirTabBar::RootPath ()</h3>
<p>获取Root路径</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>void kdk::KDirTabBar::setCurrentPath (const QString Dirpath)</h3>
<p>设置目标路径</p>
<p><b>Parameters</b></p>
<p><i>path</i></p> <h3>void kdk::KDirTabBar::setIcon (int index, const QIcon &amp; icon)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KDirTabBar::setRootPath (const QString targetPath)</h3>
<p>设置Root</p>
<p><b>Parameters</b></p>
<p><i></i></p> <h3>void kdk::KDirTabBar::setTextLength (int length)</h3>
<p>设置按钮显示字体长度</p>
<p><b>Parameters</b></p>
<p><i>int</i></p> <h3>void kdk::KDirTabBar::setVisibleDepth (const int depth)</h3>
<p>设置tabbar显示个数</p>
<p><b>Parameters</b></p>
<p><i>int</i></p> <h3>int kdk::KDirTabBar::textLength ()</h3>
<p>返回字体显示长度</p>
<p><b>Returns</b></p>
<p>int</p> <h3>int kdk::KDirTabBar::visibleDepth ()</h3>
<p>获取tabbar显示个数</p>
<p><b>Returns</b></p>
<p>int</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
