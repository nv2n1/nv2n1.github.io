---
title: "kdk_KCommentPanel(3)"
name: "kdk_kcommentpanel"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcommentpanel/"
description: "kdk::KCommentPanel – 显示用户评论的详细信息"
---

<p>kdk::KCommentPanel – 显示用户评论的详细信息</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kcommentpanel.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KCommentPanel (QWidget *parent=nullptr) void setIcon (const QIcon &amp;) 设置评论用户头像 void setTime (const QString &amp;) 设置评论时间 void setName (const QString &amp;) 设置评论用户昵称 void setText (const QString &amp;) 设置评论文本 void setGrade (StarLevel level) 设置等级</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override</p><h2>Detailed Description</h2>
<p>显示用户评论的详细信息</p>

<p><b>Since</b></p>
<p>1.0.0</p> <h2>Member Function Documentation</h2> <h3>void kdk::KCommentPanel::setGrade (<b>StarLevel</b> level)</h3>
<p>设置等级</p>
<p><b>Parameters</b></p>
<p><i>level</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
