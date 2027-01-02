---
title: "kdk_KPasswordEdit(3)"
name: "kdk_kpasswordedit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kpasswordedit/"
description: "kdk::KPasswordEdit – 密码输入框，继承于QLineEdit,支持三种不同状态显示"
---

<p>kdk::KPasswordEdit – 密码输入框，继承于QLineEdit,支持三种不同状态显示</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kpasswordedit.h&gt;</code></pre><p>Inherits QLineEdit.</p><h3>Public Member Functions</h3><p>KPasswordEdit (QWidget *parent) void setState (LoginState state) 设置状态 LoginState state () 返回状态 void setLoading (bool flag) 设置加载状态 bool isLoading () 判断是否处于加载状态 QString placeholderText () 返回placeholderText void setPlaceholderText (QString &amp;text) 设置PlaceholderText void setClearButtonEnabled (bool enable) 设置是否启用ClearButton bool isClearButtonEnabled () const 返回是否启用了ClearButton void setEchoModeBtnVisible (bool enable) 设置EchoModeBtn是否可见 bool echoModeBtnVisible () 返回EchoModeBtn是否可见 void setClearBtnVisible (bool enable) 设置ClearBtn是否可见 bool clearBtnVisible () 返回ClearBtn是否可见 void setEnabled (bool) 设置KLineEdit是否可用 void setEchoMode (EchoMode mode) setEchoMode void setUseCustomPalette (bool flag) 设置是否走默认palette</p><h3>Protected Member Functions</h3><p>void resizeEvent (QResizeEvent *event) bool eventFilter (QObject *watched, QEvent *event) QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>密码输入框，继承于QLineEdit,支持三种不同状态显示</p>
<p><b>Examples</b> <br/> <b>testpasswordedit/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
