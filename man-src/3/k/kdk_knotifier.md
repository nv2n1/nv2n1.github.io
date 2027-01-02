---
title: "kdk_KNotifier(3)"
name: "kdk_knotifier"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_knotifier/"
description: "kdk::KNotifier – 消息通知类，调用notify()发消息后会在屏幕右上角以弹窗形式展示消息内容和支持的操作 支持设置应用名称，应用图标，消息标题，消息主体内容，显示时长，添加action等"
---

<p>kdk::KNotifier – 消息通知类，调用notify()发消息后会在屏幕右上角以弹窗形式展示消息内容和支持的操作 支持设置应用名称，应用图标，消息标题，消息主体内容，显示时长，添加action等</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;knotifier.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Types</h3><p>enum ShowTime { Default = -1, AllTheTime = 0 }</p><h3>Public Member Functions</h3><p>KNotifier (QObject *parent=nullptr) uint notify () 发送消息通知请求 void setDefaultAction (const QString &amp;appName) 设置默认跳转应用，点击消息弹窗时进行跳转 void addAction (const QString &amp;appName, const QString &amp;text) 在消息弹窗中添加跳转按钮，最多可以添加三个 void setShowTime (int milliseconds) 设置消息弹窗的显示时长，Default为系统默认时长，AllTheTime为常驻消息 void setAppName (const QString &amp;appName) 设置消息弹窗应用名称 void setBodyText (const QString &amp;bodyText) 设置消息弹窗主内容 void setSummary (const QString &amp;summary) 设置消息弹窗标题 void setAppIcon (const QString &amp;iconName) 设置消息弹窗应用图标，仅支持系统图标 void setReplaceId (const uint id) 设置替换消息弹窗的id替换通知即更新通知内容，在通知还未消失时，更新通知弹窗的主题、正文、跳转动作和按钮。</p><h3>Static Public Member Functions</h3><p>static void closeNotification (uint id) 主动关闭消息弹窗</p><h2>Detailed Description</h2>
<p>消息通知类，调用notify()发消息后会在屏幕右上角以弹窗形式展示消息内容和支持的操作 支持设置应用名称，应用图标，消息标题，消息主体内容，显示时长，添加action等</p> <h2>Member Function Documentation</h2> <h3>void kdk::KNotifier::addAction (const QString &amp; appName, const QString &amp; text)</h3>
<p>在消息弹窗中添加跳转按钮，最多可以添加三个</p>
<p><b>Parameters</b></p>
<p><i>按钮显示文本</i>
<br/>
<i>跳转应用名称</i></p> <h3>static void kdk::KNotifier::closeNotification (uint id) [static]</h3>
<p>主动关闭消息弹窗</p>
<p><b>Parameters</b></p>
<p><i>id</i></p> <h3>uint kdk::KNotifier::notify ()</h3>
<p>发送消息通知请求</p>
<p><b>Returns</b></p>
<p>返回消息通知id</p> <h3>void kdk::KNotifier::setAppIcon (const QString &amp; iconName)</h3>
<p>设置消息弹窗应用图标，仅支持系统图标</p>
<p><b>Parameters</b></p>
<p><i>图标名称</i></p> <h3>void kdk::KNotifier::setAppName (const QString &amp; appName)</h3>
<p>设置消息弹窗应用名称</p>
<p><b>Parameters</b></p>
<p><i>应用名称</i></p> <h3>void kdk::KNotifier::setBodyText (const QString &amp; bodyText)</h3>
<p>设置消息弹窗主内容</p>
<p><b>Parameters</b></p>
<p><i>主内容</i></p> <h3>void kdk::KNotifier::setDefaultAction (const QString &amp; appName)</h3>
<p>设置默认跳转应用，点击消息弹窗时进行跳转</p>
<p><b>Parameters</b></p>
<p><i>应用名称</i></p> <h3>void kdk::KNotifier::setReplaceId (const uint id)</h3>
<p>设置替换消息弹窗的id替换通知即更新通知内容，在通知还未消失时，更新通知弹窗的主题、正文、跳转动作和按钮。</p>
<p><b>Parameters</b></p>
<p><i>id</i></p> <h3>void kdk::KNotifier::setShowTime (int milliseconds)</h3>
<p>设置消息弹窗的显示时长，Default为系统默认时长，AllTheTime为常驻消息</p>
<p><b>Parameters</b></p>
<p><i>毫秒数</i></p> <h3>void kdk::KNotifier::setSummary (const QString &amp; summary)</h3>
<p>设置消息弹窗标题</p>
<p><b>Parameters</b></p>
<p><i>标题</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-DESKTOP from the source code.</p>
