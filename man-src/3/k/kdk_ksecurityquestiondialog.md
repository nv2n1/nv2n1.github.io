---
title: "kdk_KSecurityQuestionDialog(3)"
name: "kdk_ksecurityquestiondialog"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ksecurityquestiondialog/"
description: "kdk::KSecurityQuestionDialog – 继承自 KDialog，"
---

<p>kdk::KSecurityQuestionDialog – 继承自 KDialog，</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ksecurityquestiondialog.h&gt;</code></pre><p>Inherits kdk::KDialog.</p><h3>Public Member Functions</h3><p>KSecurityQuestionDialog (QWidget *parent=nullptr) void setTitleText (const QString &amp;text) 设置对话框标题 void addSecurityQuestionItem (const int count, bool mutex) 添加安全问题控件 Label combox Label lineedit tipsLabel void addSecurityQuestionItem (const int count, bool mutex, bool isVerify) 添加安全问题控件 Label combox/lineedit Label lineedit tipsLabel void initQustionCombox (const QStringList &amp;questionlist) 添加下拉框选项列表 QLabel * questionLabel (const int questionIndex) 获取下拉框左侧Label QComboBox * questionCombox (const int questionIndex) 获取combox QLabel * answerLabel (const int answerIndex) 获取lineedit左侧label QLineEdit * answerLineedit (const int answerIndex) 获取 lineedit QLabel * tipsLabel (const int index) 获取提示 label KPushButton * cancelButton () 获取取消按钮 KPushButton * confirmButton () 获取确认按钮</p><p>Public Member Functions inherited from kdk::KDialog KDialog (QWidget *parent=nullptr) void setWindowIcon (const QIcon &amp;icon) 设置对话框图标 void setWindowIcon (const QString &amp;iconName) 设置对话框图标 void setWindowTitle (const QString &amp;) 设置对话框标题名称 QPushButton * maximumButton () 获取最大化按钮 QPushButton * minimumButton () 获取最小化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取下拉菜单按钮 QWidget * mainWidget () 获取主内容区Widget KWindowButtonBar * windowButtonBar () windowButtonBar KIconBar * iconBar () iconBar</p><h3>Protected Member Functions</h3><pre><code>void keyPressEvent (QKeyEvent *)
Protected Member Functions inherited from kdk::KDialog
bool eventFilter (QObject *target, QEvent *event) override
void changeTheme ()
void changeIconStyle ()
QBoxLayout * mainLayout ()</code></pre><h2>Detailed Description</h2>
<p>继承自 KDialog，</p>

<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Member Function Documentation</h2> <h3>void kdk::KSecurityQuestionDialog::addSecurityQuestionItem (const int count, bool mutex)</h3>
<p>添加安全问题控件 Label combox Label lineedit tipsLabel</p>
<p><b>Parameters</b></p>
<p><i>count</i> 控件个数
<br/>
<i>mutex</i> 是否开启下拉框互斥校验，若开启后，已被选择项，在其他下拉框中被置灰</p> <h3>void kdk::KSecurityQuestionDialog::addSecurityQuestionItem (const int count, bool mutex, bool isVerify)</h3>
<p>添加安全问题控件 Label combox/lineedit Label lineedit tipsLabel</p>
<p><b>Parameters</b></p>
<p><i>count</i> 控件个数
<br/>
<i>mutex</i> 是否开启下拉框互斥校验，若开启后，已被选择项，在其他下拉框中被置灰
<br/>
<i>isVerify</i> 是否为校验窗口</p> <h3>QLabel * kdk::KSecurityQuestionDialog::answerLabel (const int answerIndex)</h3>
<p>获取lineedit左侧label</p>
<p><b>Parameters</b></p>
<p><i>answerIndex</i> item索引 [0,count)</p>
<p><b>Returns</b></p>
<p>QLabel lineedit左侧label，若未获取到，返回nullptr</p> <h3>QLineEdit * kdk::KSecurityQuestionDialog::answerLineedit (const int answerIndex)</h3>
<p>获取 lineedit</p>
<p><b>Parameters</b></p>
<p><i>answerIndex</i> item索引 [0,count)</p>
<p><b>Returns</b></p>
<p>QLineEdit lineedit，若未获取到，返回nullptr</p> <h3><b>KPushButton</b> * kdk::KSecurityQuestionDialog::cancelButton ()</h3>
<p>获取取消按钮</p>
<p><b>Returns</b></p>
<p><b>KPushButton</b></p> <h3><b>KPushButton</b> * kdk::KSecurityQuestionDialog::confirmButton ()</h3>
<p>获取确认按钮</p>
<p><b>Returns</b></p>
<p><b>KPushButton</b></p> <h3>void kdk::KSecurityQuestionDialog::initQustionCombox (const QStringList &amp; questionlist)</h3>
<p>添加下拉框选项列表</p>
<p><b>Parameters</b></p>
<p><i>questionlist</i></p> <h3>QComboBox * kdk::KSecurityQuestionDialog::questionCombox (const int questionIndex)</h3>
<p>获取combox</p>
<p><b>Parameters</b></p>
<p><i>questionIndex</i> item索引 [0,count)</p>
<p><b>Returns</b></p>
<p>QComboBox 下拉框，若未获取到，返回nullptr</p> <h3>QLabel * kdk::KSecurityQuestionDialog::questionLabel (const int questionIndex)</h3>
<p>获取下拉框左侧Label</p>
<p><b>Parameters</b></p>
<p><i>questionIndex</i> item索引 [0,count)</p>
<p><b>Returns</b></p>
<p>QLabel 下拉框左侧Label，若未获取到，返回nullptr</p> <h3>void kdk::KSecurityQuestionDialog::setTitleText (const QString &amp; text)</h3>
<p>设置对话框标题</p>
<p><b>Parameters</b></p>
<p><i>text</i> 标题</p> <h3>QLabel * kdk::KSecurityQuestionDialog::tipsLabel (const int index)</h3>
<p>获取提示 label</p>
<p><b>Parameters</b></p>
<p><i>index</i> item 索引 [0,count)</p>
<p><b>Returns</b></p>
<p>QLabel 提示label，若未获取到，返回nullptr</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
