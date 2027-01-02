---
title: "kdk_KSecurityLevelBar(3)"
name: "kdk_ksecuritylevelbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ksecuritylevelbar/"
description: "kdk::KSecurityLevelBar – 密码安全等级提示条，支持三个安全等级"
---

<p>kdk::KSecurityLevelBar – 密码安全等级提示条，支持三个安全等级</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ksecuritylevelbar.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KSecurityLevelBar (QWidget *parent=nullptr) void setSecurityLevel (SecurityLevel level) 设置安全等级 SecurityLevel securityLevel () 获取安全等级</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>密码安全等级提示条，支持三个安全等级</p>
<p><b>Examples</b> <br/> <b>testsecuritylevelbar/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
