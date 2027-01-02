---
title: "kdk_KDragWidget(3)"
name: "kdk_kdragwidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kdragwidget/"
description: "kdk::KDragWidget – 拖动文件或文件夹，可识别并获取文件或文件夹路径"
---

<p>kdk::KDragWidget – 拖动文件或文件夹，可识别并获取文件或文件夹路径</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kdragwidget.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Signals</h3><p>void getPath (QString) void getPathList (QStringList) 获取列表信号</p><h3>Public Member Functions</h3><p>KDragWidget (QWidget *parent=nullptr) KPushButton * iconButton () iconButton QLabel * textLabel () textLabel QFileDialog * fileDialog () fileDialog void setNameFilter (const QString &amp;filter) 将文件对话框中使用的过滤器设置为给定的过滤器。 void setNameFilters (const QStringList &amp;filters) 设置文件对话框中使用的过滤器。</p><h3>Protected Member Functions</h3><pre><code>void mouseMoveEvent (QMouseEvent *event)
void mousePressEvent (QMouseEvent *event)
void mouseReleaseEvent (QMouseEvent *event)
void keyPressEvent (QKeyEvent *event)
void keyReleaseEvent (QKeyEvent *event)
void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)
void dragEnterEvent (QDragEnterEvent *event)
void dragLeaveEvent (QDragLeaveEvent *event)
void dragMoveEvent (QDragMoveEvent *event)
void dropEvent (QDropEvent *event)</code></pre><h2>Detailed Description</h2>
<p>拖动文件或文件夹，可识别并获取文件或文件夹路径</p>

<p><b>Since</b></p>
<p>2.3.1.0</p> <h2>Member Function Documentation</h2> <h3>QFileDialog * kdk::KDragWidget::fileDialog ()</h3>
<p>fileDialog</p>
<p><b>Returns</b></p>
<p>返回QFiledialog</p> <h3>void kdk::KDragWidget::getPathList (QStringList) [signal]<b></b></h3>
<p>获取列表信号</p>
<p><b>Since</b></p>
<p>2.5.1.2-0k1.0</p> <h3><b>KPushButton</b> * kdk::KDragWidget::iconButton ()</h3>
<p>iconButton</p>
<p><b>Returns</b></p>
<p>返回iconbutton</p> <h3>void kdk::KDragWidget::setNameFilter (const QString &amp; filter)</h3>
<p>将文件对话框中使用的过滤器设置为给定的过滤器。</p>
<p><b>Parameters</b></p>
<p><i>filter</i></p> <h3>void kdk::KDragWidget::setNameFilters (const QStringList &amp; filters)</h3>
<p>设置文件对话框中使用的过滤器。</p>
<p><b>Parameters</b></p>
<p><i>filters</i></p> <h3>QLabel * kdk::KDragWidget::textLabel ()</h3>
<p>textLabel</p>
<p><b>Returns</b></p>
<p>返回textlabel</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
