---
title: "InputBoxModule(3)"
name: "inputboxmodule"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inputboxmodule/"
description: "InputBoxModule – InputBoxModule"
---

<p>InputBoxModule – InputBoxModule</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KPasswordEdit 密码输入框，继承于QLineEdit,支持三种不同状态显示 class kdk::KSearchLineEdit 搜索输入框，可搜索匹配条件的item</p><h3>Enumerations</h3><p>enum kdk::LoginState { Ordinary, LoginSuccess, LoginFailed } 支持三种状态</p><h3>Functions</h3><p>kdk::KPasswordEdit::KPasswordEdit (QWidget *parent) void kdk::KPasswordEdit::setState (LoginState state) 设置状态 LoginState kdk::KPasswordEdit::state () 返回状态 void kdk::KPasswordEdit::setLoading (bool flag) 设置加载状态 bool kdk::KPasswordEdit::isLoading () 判断是否处于加载状态 QString kdk::KPasswordEdit::placeholderText () 返回placeholderText void kdk::KPasswordEdit::setPlaceholderText (QString &amp;text) 设置PlaceholderText void kdk::KPasswordEdit::setClearButtonEnabled (bool enable) 设置是否启用ClearButton bool kdk::KPasswordEdit::isClearButtonEnabled () const 返回是否启用了ClearButton void kdk::KPasswordEdit::setEchoModeBtnVisible (bool enable) 设置EchoModeBtn是否可见 bool kdk::KPasswordEdit::echoModeBtnVisible () 返回EchoModeBtn是否可见 void kdk::KPasswordEdit::setClearBtnVisible (bool enable) 设置ClearBtn是否可见 bool kdk::KPasswordEdit::clearBtnVisible () 返回ClearBtn是否可见 void kdk::KPasswordEdit::setEnabled (bool) 设置KLineEdit是否可用 void kdk::KPasswordEdit::setEchoMode (EchoMode mode) setEchoMode void kdk::KPasswordEdit::setUseCustomPalette (bool flag) 设置是否走默认palette void kdk::KPasswordEdit::resizeEvent (QResizeEvent *event) bool kdk::KPasswordEdit::eventFilter (QObject *watched, QEvent *event) QSize kdk::KPasswordEdit::sizeHint () const override kdk::KSearchLineEdit::KSearchLineEdit (QWidget *parent=nullptr) void kdk::KSearchLineEdit::setEnabled (bool) 设置是否可用 bool kdk::KSearchLineEdit::isEnabled () 返回是否可用 void kdk::KSearchLineEdit::setClearButtonEnabled (bool enable) 设置是否显示清除按钮 bool kdk::KSearchLineEdit::isClearButtonEnabled () const 返回是否显示清除按钮 QString kdk::KSearchLineEdit::placeholderText () const 返回placeholder void kdk::KSearchLineEdit::setPlaceholderText (const QString &amp;) 设置placeholder Qt::Alignment kdk::KSearchLineEdit::placeholderAlignment () const 返回placeholder的对齐方式 void kdk::KSearchLineEdit::setPlaceholderAlignment (Qt::Alignment flag) 设置placeholder的对齐方式 Qt::Alignment kdk::KSearchLineEdit::alignment () const 设置输入文本的对齐方式 void kdk::KSearchLineEdit::setAlignment (Qt::Alignment flag) 设置输入文本的对齐方式返回 void kdk::KSearchLineEdit::setTranslucent (bool flag) 设置是否启用半透明效果 bool kdk::KSearchLineEdit::isTranslucent () 获取是否启用半透明效果 void kdk::KSearchLineEdit::reloadStyle () 重新加载style KToolButton * kdk::KSearchLineEdit::customButton () 获取自定义按钮 void kdk::KSearchLineEdit::setGradation (bool flag) 是否启用渐变色 void kdk::KSearchLineEdit::setCustomButtonVisible (bool flag) 设置智能语义按钮是否可见 bool kdk::KSearchLineEdit::isCustomButtonVisible () 返回智能语义按钮是否可见 bool kdk::KSearchLineEdit::eventFilter (QObject *watched, QEvent *event) void kdk::KSearchLineEdit::resizeEvent (QResizeEvent *event) void kdk::KSearchLineEdit::setVisible (bool visible) void kdk::KSearchLineEdit::paintEvent (QPaintEvent *event) QSize kdk::KSearchLineEdit::sizeHint () const override</p><h3>Public Slots</h3><pre><code>void kdk::KSearchLineEdit::clear ()</code></pre><h2>Detailed Description</h2>
<p><b>Since</b></p>
<p>2.5.2.0 {</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>kdk::LoginState</b></h3>
<p>支持三种状态</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h2>Function Documentation</h2> <h3>Qt::Alignment kdk::KSearchLineEdit::alignment () const</h3>
<p>设置输入文本的对齐方式</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPasswordEdit::clearBtnVisible ()</h3>
<p>返回ClearBtn是否可见</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3><b>KToolButton</b> * kdk::KSearchLineEdit::customButton ()</h3>
<p>获取自定义按钮</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>2.4.1.0</p> <h3>bool kdk::KPasswordEdit::echoModeBtnVisible ()</h3>
<p>返回EchoModeBtn是否可见</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3>bool kdk::KPasswordEdit::isClearButtonEnabled () const</h3>
<p>返回是否启用了ClearButton</p>
<p><b>Returns</b></p>  <h3>bool kdk::KSearchLineEdit::isClearButtonEnabled () const</h3>
<p>返回是否显示清除按钮</p>
<p><b>Returns</b></p>  <h3>bool kdk::KSearchLineEdit::isCustomButtonVisible ()</h3>
<p>返回智能语义按钮是否可见</p>
<p><b>Returns</b></p>
<p>bool</p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>bool kdk::KSearchLineEdit::isEnabled ()</h3>
<p>返回是否可用</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPasswordEdit::isLoading ()</h3>
<p>判断是否处于加载状态</p>
<p><b>Returns</b></p>  <h3>bool kdk::KSearchLineEdit::isTranslucent ()</h3>
<p>获取是否启用半透明效果</p>
<p><b>Since</b></p>
<p>1.2.0</p>
<p><b>Returns</b></p>
<p>flag</p> <h3>Qt::Alignment kdk::KSearchLineEdit::placeholderAlignment () const</h3>
<p>返回placeholder的对齐方式</p>
<p><b>Returns</b></p>  <h3>QString kdk::KPasswordEdit::placeholderText ()</h3>
<p>返回placeholderText</p>
<p><b>Returns</b></p>  <h3>QString kdk::KSearchLineEdit::placeholderText () const</h3>
<p>返回placeholder</p>
<p><b>Returns</b></p>  <h3>void kdk::KSearchLineEdit::reloadStyle ()</h3>
<p>重新加载style</p>
<p><b>Since</b></p>
<p>2.0.2.1</p> <h3>void kdk::KSearchLineEdit::setAlignment (Qt::Alignment flag)</h3>
<p>设置输入文本的对齐方式返回</p>
<p><b>Returns</b></p>  <h3>void kdk::KPasswordEdit::setClearBtnVisible (bool enable)</h3>
<p>设置ClearBtn是否可见</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KPasswordEdit::setClearButtonEnabled (bool enable)</h3>
<p>设置是否启用ClearButton</p>
<p><b>Parameters</b></p>
<p><i>enable</i></p> <h3>void kdk::KSearchLineEdit::setClearButtonEnabled (bool enable)</h3>
<p>设置是否显示清除按钮</p>
<p><b>Returns</b></p>  <h3>void kdk::KSearchLineEdit::setCustomButtonVisible (bool flag)</h3>
<p>设置智能语义按钮是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>void kdk::KPasswordEdit::setEchoMode (EchoMode mode)</h3>
<p>setEchoMode</p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KPasswordEdit::setEchoModeBtnVisible (bool enable)</h3>
<p>设置EchoModeBtn是否可见</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KPasswordEdit::setEnabled (bool)</h3>
<p>设置KLineEdit是否可用</p>
<p><b>Returns</b></p>  <h3>void kdk::KSearchLineEdit::setGradation (bool flag)</h3>
<p>是否启用渐变色</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>void kdk::KPasswordEdit::setLoading (bool flag)</h3>
<p>设置加载状态</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KSearchLineEdit::setPlaceholderAlignment (Qt::Alignment flag)</h3>
<p>设置placeholder的对齐方式</p>
<p><b>Returns</b></p>  <h3>void kdk::KSearchLineEdit::setPlaceholderText (const QString &amp;)</h3>
<p>设置placeholder</p>
<p><b>Returns</b></p>  <h3>void kdk::KPasswordEdit::setPlaceholderText (QString &amp; text)</h3>
<p>设置PlaceholderText</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KPasswordEdit::setState (<b>LoginState</b> state)</h3>
<p>设置状态</p>
<p><b>Parameters</b></p>
<p><i>state</i></p> <h3>void kdk::KSearchLineEdit::setTranslucent (bool flag)</h3>
<p>设置是否启用半透明效果</p>
<p><b>Since</b></p>
<p>1.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPasswordEdit::setUseCustomPalette (bool flag)</h3>
<p>设置是否走默认palette</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3><b>LoginState</b> kdk::KPasswordEdit::state ()</h3>
<p>返回状态</p>
<p><b>Returns</b></p>  <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
