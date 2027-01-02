---
title: "kdk_KMessageBox(3)"
name: "kdk_kmessagebox"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kmessagebox/"
description: "kdk::KMessageBox – 继承自KDialog，提供一个可自定义设置按钮和图标的对话框，类似QMessageBox"
---

<p>kdk::KMessageBox – 继承自KDialog，提供一个可自定义设置按钮和图标的对话框，类似QMessageBox</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kmessagebox.h&gt;</code></pre><p>Inherits kdk::KDialog.</p><h3>Public Types</h3><pre><code>enum Icon { NoIcon = 0, Information = 1, Warning = 2, Critical = 3, Question = 4 }
The Icon enum，icon的五种类型，与 QMessageDialogOptions::Icon 保持同步 enum ButtonRole { InvalidRole = -1, AcceptRole, RejectRole, DestructiveRole, ActionRole, HelpRole, YesRole, NoRole, ResetRole, ApplyRole, NRoles }
The ButtonRole enum，可供设置的按钮role. enum StandardButton { NoButton = 0x00000000, Ok = 0x00000400, Save = 0x00000800, SaveAll = 0x00001000, Open = 0x00002000, Yes = 0x00004000, YesToAll = 0x00008000, No = 0x00010000, NoToAll = 0x00020000, Abort = 0x00040000, Retry = 0x00080000, Ignore = 0x00100000, Close = 0x00200000, Cancel = 0x00400000, Discard = 0x00800000, Help = 0x01000000, Apply = 0x02000000, Reset = 0x04000000, RestoreDefaults = 0x08000000, FirstButton = Ok, LastButton = RestoreDefaults, YesAll = YesToAll, NoAll = NoToAll, Default = 0x00000100, Escape = 0x00000200, FlagMask = 0x00000300, ButtonMask = ~FlagMask }
The StandardButton enum，可供添加的按钮类型,与 QDialogButtonBox::StandardButton 和 QPlatformDialogHelper::StandardButton 保持同步 typedef StandardButton Button</code></pre><h3>Signals</h3><pre><code>void buttonClicked (QAbstractButton *button)</code></pre><h3>Public Member Functions</h3><p>KMessageBox (QWidget *parent=nullptr) void setCustomIcon (const QIcon &amp;icon) 自定义KMessageBox的提示图标 void addButton (QAbstractButton *button, ButtonRole role) 添加一个自定义按钮 QPushButton * addButton (const QString &amp;text, ButtonRole role) 添加设置好文本的按钮 QPushButton * addButton (StandardButton button) 添加一个标准按钮并且返回这个按钮 void removeButton (QAbstractButton *button) 移除一个按钮 QAbstractButton * button (StandardButton which) const 返回与标准按钮对应的指针，如果此消息框中不存在标准按钮，则返回0。 QList&lt; QAbstractButton * &gt; buttons () const 返回已添加到消息框中的所有按钮的列表 KMessageBox::ButtonRole buttonRole (QAbstractButton *button) const 返回指定按钮的按钮角色，如果按钮为0或尚未添加到消息框中，此函数将返回InvalidRole QCheckBox * checkBox () const 返回KMessageBox中显示的复选框 void setCheckBox (QCheckBox *cb) 设置KMessageBox显示的复选框，未设置则为0 QString text () const 获取KMessageBox的文本 void setText (const QString &amp;text) 设置KMessageBox的文本 QString informativeText () const 获取KMessageBox信息性文本的描述 void setInformativeText (const QString &amp;text) 设置KMessageBox信息性文本的描述 Icon icon () const 获取KMessageBox的图标 void setIcon (Icon icon) 设置KMessageBox的图标 QPixmap iconPixmap () const 返回当前KMessageBox的icon void setIconPixmap (const QPixmap &amp;pixmap) 设置当前KMessageBox的icon KMessageBox::StandardButtons standardButtons () const KMessageBox中标准按钮的集合 void setStandardButtons (KMessageBox::StandardButtons buttons) 设置多个标准按钮 KMessageBox::StandardButton standardButton (QAbstractButton *button) const 返回与给定按钮对应的标准按钮枚举值，如果给定按钮不是标准按钮，则返回NoButton QPushButton * defaultButton () const 返回KMessageBox的默认按钮 void setDefaultButton (QPushButton *button) 设置KMessageBox的默认按钮 void setDefaultButton (KMessageBox::StandardButton button) 设置KMessageBox的默认按钮 QAbstractButton * clickedButton () const 返回被点击的按钮 QLabel * informativeLabel () 返回informativeLabel</p><p>Public Member Functions inherited from kdk::KDialog KDialog (QWidget *parent=nullptr) void setWindowIcon (const QIcon &amp;icon) 设置对话框图标 void setWindowIcon (const QString &amp;iconName) 设置对话框图标 void setWindowTitle (const QString &amp;) 设置对话框标题名称 QPushButton * maximumButton () 获取最大化按钮 QPushButton * minimumButton () 获取最小化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取下拉菜单按钮 QWidget * mainWidget () 获取主内容区Widget KWindowButtonBar * windowButtonBar () windowButtonBar KIconBar * iconBar () iconBar</p><h3>Static Public Member Functions</h3><p>static QPixmap standardIcon (Icon icon) 返回用于标准图标的pixmap。 static StandardButton information (QWidget *parent, const QString &amp;title, const QString &amp;text, StandardButtons buttons=Ok, StandardButton defaultButton=NoButton) 打开带有给定标题和文本的信息消息框。对话框最多可以有三个按钮 static StandardButton question (QWidget *parent, const QString &amp;title, const QString &amp;text, StandardButtons buttons=StandardButtons(Yes|No), StandardButton defaultButton=NoButton) 打开一个带有给定标题和文本的问题消息框 static StandardButton warning (QWidget *parent, const QString &amp;title, const QString &amp;text, StandardButtons buttons=Ok, StandardButton defaultButton=NoButton) 打开一个带有给定标题和文本的警告消息框 static StandardButton critical (QWidget *parent, const QString &amp;title, const QString &amp;text, StandardButtons buttons=Ok, StandardButton defaultButton=NoButton) 用给定的标题和文本打开一个关键信息框 static StandardButton success (QWidget *parent, const QString &amp;title, const QString &amp;text, StandardButtons buttons=Ok, StandardButton defaultButton=NoButton) 用给定的标题和文本打开一个成功消息框</p><h3>Protected Member Functions</h3><p>bool event (QEvent *e) override</p><pre><code>Protected Member Functions inherited from kdk::KDialog
bool eventFilter (QObject *target, QEvent *event) override
void changeTheme ()
void changeIconStyle ()
QBoxLayout * mainLayout ()</code></pre><h2>Detailed Description</h2>
<p>继承自KDialog，提供一个可自定义设置按钮和图标的对话框，类似QMessageBox</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>QPushButton * kdk::KMessageBox::addButton (const QString &amp; text, <b>ButtonRole</b> role)</h3>
<p>添加设置好文本的按钮</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>role</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::KMessageBox::addButton (QAbstractButton * button, <b>ButtonRole</b> role)</h3>
<p>添加一个自定义按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>role</i></p> <h3>QPushButton * kdk::KMessageBox::addButton (<b>StandardButton</b> button)</h3>
<p>添加一个标准按钮并且返回这个按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p>
<p><b>Returns</b></p>
 <h3>QAbstractButton * kdk::KMessageBox::button (<b>StandardButton</b> which) const</h3>
<p>返回与标准按钮对应的指针，如果此消息框中不存在标准按钮，则返回0。</p>
<p><b>Parameters</b></p>
<p><i>which</i></p>
<p><b>Returns</b></p>
 <h3><b>KMessageBox::ButtonRole</b> kdk::KMessageBox::buttonRole (QAbstractButton * button) const</h3>
<p>返回指定按钮的按钮角色，如果按钮为0或尚未添加到消息框中，此函数将返回InvalidRole</p>
<p><b>Parameters</b></p>
<p><i>button</i></p>
<p><b>Returns</b></p>
 <h3>QList&lt; QAbstractButton * &gt; kdk::KMessageBox::buttons () const</h3>
<p>返回已添加到消息框中的所有按钮的列表</p>
<p><b>Returns</b></p>  <h3>QCheckBox * kdk::KMessageBox::checkBox () const</h3>
<p>返回KMessageBox中显示的复选框</p>
<p><b>Returns</b></p>  <h3>QAbstractButton * kdk::KMessageBox::clickedButton () const</h3>
<p>返回被点击的按钮</p>
<p><b>Returns</b></p>  <h3>static <b>StandardButton</b> kdk::KMessageBox::critical (QWidget * parent, const QString &amp; title, const QString &amp; text, StandardButtons buttons = Ok<b>, </b><b>StandardButton</b><b> defaultButton = NoButton</b><b>) [static]</b><b></b></h3>
<p>用给定的标题和文本打开一个关键信息框</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>title</i>
<br/>
<i>text</i>
<br/>
<i>buttons</i>
<br/>
<i>defaultButton</i></p>
<p><b>Returns</b></p>
 <h3>QPushButton * kdk::KMessageBox::defaultButton () const</h3>
<p>返回KMessageBox的默认按钮</p>
<p><b>Returns</b></p>  <h3><b>Icon</b> kdk::KMessageBox::icon () const</h3>
<p>获取KMessageBox的图标</p>
<p><b>Returns</b></p>  <h3>QPixmap kdk::KMessageBox::iconPixmap () const</h3>
<p>返回当前KMessageBox的icon</p>
<p><b>Returns</b></p>  <h3>static <b>StandardButton</b> kdk::KMessageBox::information (QWidget * parent, const QString &amp; title, const QString &amp; text, StandardButtons buttons = Ok<b>, </b><b>StandardButton</b><b> defaultButton = NoButton</b><b>) [static]</b><b></b></h3>
<p>打开带有给定标题和文本的信息消息框。对话框最多可以有三个按钮</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>title</i>
<br/>
<i>text</i>
<br/>
<i>buttons</i>
<br/>
<i>defaultButton</i></p>
<p><b>Returns</b></p>
 <h3>QLabel * kdk::KMessageBox::informativeLabel ()</h3>
<p>返回informativeLabel</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>3.0.1.0</p> <h3>QString kdk::KMessageBox::informativeText () const</h3>
<p>获取KMessageBox信息性文本的描述</p>
<p><b>Returns</b></p>  <h3>static <b>StandardButton</b> kdk::KMessageBox::question (QWidget * parent, const QString &amp; title, const QString &amp; text, StandardButtons buttons = StandardButtons(Yes|No)<b>, </b><b>StandardButton</b><b> defaultButton = NoButton</b><b>) [static]</b><b></b></h3>
<p>打开一个带有给定标题和文本的问题消息框</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>title</i>
<br/>
<i>text</i>
<br/>
<i>buttons</i>
<br/>
<i>defaultButton</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::KMessageBox::removeButton (QAbstractButton * button)</h3>
<p>移除一个按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>void kdk::KMessageBox::setCheckBox (QCheckBox * cb)</h3>
<p>设置KMessageBox显示的复选框，未设置则为0</p>
<p><b>Parameters</b></p>
<p><i>cb</i></p> <h3>void kdk::KMessageBox::setCustomIcon (const QIcon &amp; icon)</h3>
<p>自定义KMessageBox的提示图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KMessageBox::setDefaultButton (<b>KMessageBox::StandardButton</b> button)</h3>
<p>设置KMessageBox的默认按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>void kdk::KMessageBox::setDefaultButton (QPushButton * button)</h3>
<p>设置KMessageBox的默认按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>void kdk::KMessageBox::setIcon (<b>Icon</b> icon)</h3>
<p>设置KMessageBox的图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KMessageBox::setIconPixmap (const QPixmap &amp; pixmap)</h3>
<p>设置当前KMessageBox的icon</p>
<p><b>Parameters</b></p>
<p><i>pixmap</i></p> <h3>void kdk::KMessageBox::setInformativeText (const QString &amp; text)</h3>
<p>设置KMessageBox信息性文本的描述</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KMessageBox::setStandardButtons (KMessageBox::StandardButtons buttons)</h3>
<p>设置多个标准按钮</p>
<p><b>Parameters</b></p>
<p><i>buttons</i></p> <h3>void kdk::KMessageBox::setText (const QString &amp; text)</h3>
<p>设置KMessageBox的文本</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3><b>KMessageBox::StandardButton</b> kdk::KMessageBox::standardButton (QAbstractButton * button) const</h3>
<p>返回与给定按钮对应的标准按钮枚举值，如果给定按钮不是标准按钮，则返回NoButton</p>
<p><b>Parameters</b></p>
<p><i>button</i></p>
<p><b>Returns</b></p>
 <h3>KMessageBox::StandardButtons kdk::KMessageBox::standardButtons () const</h3>
<p>KMessageBox中标准按钮的集合</p>
<p><b>Returns</b></p>  <h3>static QPixmap kdk::KMessageBox::standardIcon (<b>Icon</b> icon) [static]<b></b></h3>
<p>返回用于标准图标的pixmap。</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p>
<p><b>Returns</b></p>
 <h3>static <b>StandardButton</b> kdk::KMessageBox::success (QWidget * parent, const QString &amp; title, const QString &amp; text, StandardButtons buttons = Ok<b>, </b><b>StandardButton</b><b> defaultButton = NoButton</b><b>) [static]</b><b></b></h3>
<p>用给定的标题和文本打开一个成功消息框</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>title</i>
<br/>
<i>text</i>
<br/>
<i>buttons</i>
<br/>
<i>defaultButton</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KMessageBox::text () const</h3>
<p>获取KMessageBox的文本</p>
<p><b>Returns</b></p>  <h3>static <b>StandardButton</b> kdk::KMessageBox::warning (QWidget * parent, const QString &amp; title, const QString &amp; text, StandardButtons buttons = Ok<b>, </b><b>StandardButton</b><b> defaultButton = NoButton</b><b>) [static]</b><b></b></h3>
<p>打开一个带有给定标题和文本的警告消息框</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>title</i>
<br/>
<i>text</i>
<br/>
<i>buttons</i>
<br/>
<i>defaultButton</i></p>
<p><b>Returns</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
