---
title: "DialogBoxModule(3)"
name: "dialogboxmodule"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dialogboxmodule/"
description: "DialogBoxModule – DialogBoxModule"
---

<p>DialogBoxModule – DialogBoxModule</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KAboutDialog 关于对话框，支持两种样式，一种是无特定说明的，另一种是有特定说明的。 class kdk::KDialog 继承自 QDialog，支持响应式主题背景切换和图标主题切换、 标题颜色响应窗口激活状态 class kdk::KInputDialog 输入对话框，接口与 QInputDialog 相同。 class kdk::KProgressDialog 进度对话框，会实时显示当前进度 class kdk::KUninstallDialog 卸载对话框，当用户卸载时可能会弹出此提示对话框</p><h3>Enumerations</h3><p>enum InputDialogOption { NoButtons = 0x00000001, UseListViewForComboBoxItems = 0x00000002, UsePlainTextEditForTextInput = 0x00000004 } enum InputMode { TextInput, IntInput, DoubleInput } enum kdk::BarType { ScrollBar, NothingBar, NormalBar, SpeedBar } 支持三种样式</p><h3>Functions</h3><pre><code>kdk::KAboutDialog::KAboutDialog (QWidget *parent=nullptr, const QIcon &amp;appIcon=QIcon(), const QString &amp;appName='', const QString &amp;appVersion='', const QString &amp;appInfo='')
void kdk::KAboutDialog::setAppIcon (const QIcon &amp;icon)
设置应用程序图标 void kdk::KAboutDialog::setAppName (const QString &amp;appName)
设置应用程序名称 QString kdk::KAboutDialog::appName ()
获取应用程序名称 void kdk::KAboutDialog::setAppVersion (const QString &amp;appVersion)
设置应用程序版本号 QString kdk::KAboutDialog::appVersion ()
获取应用程序版本号 void kdk::KAboutDialog::setBodyText (const QString &amp;bodyText)
设置具体的说明内容 QString kdk::KAboutDialog::bodyText ()
获取具体的说明内容 void kdk::KAboutDialog::setAppSupport (const QString &amp;appSupport)
设置服务与支持邮箱，有默认缺省 QString kdk::KAboutDialog::appSupport ()
获取服务与支持邮箱 void kdk::KAboutDialog::setBodyTextVisiable (bool flag)
设置是否显示说明内容,应设计要求，1.2.0.9中不再显示说明内容 void kdk::KAboutDialog::setAppPrivacyLabelVisible (bool flag)
设置隐私按钮是否可见 bool kdk::KAboutDialog::AppPrivacyLabelIsVisible ()
返回隐私按钮是否可见 void kdk::KAboutDialog::changeTheme () override
void kdk::KAboutDialog::paintEvent (QPaintEvent *paintEvent) override
kdk::KDialog::KDialog (QWidget *parent=nullptr)
void kdk::KDialog::setWindowIcon (const QIcon &amp;icon)
设置对话框图标 void kdk::KDialog::setWindowIcon (const QString &amp;iconName)
设置对话框图标 void kdk::KDialog::setWindowTitle (const QString &amp;)
设置对话框标题名称 QPushButton * kdk::KDialog::maximumButton ()
获取最大化按钮 QPushButton * kdk::KDialog::minimumButton ()
获取最小化按钮 QPushButton * kdk::KDialog::closeButton ()
获取关闭按钮 KMenuButton * kdk::KDialog::menuButton ()
获取下拉菜单按钮 QWidget * kdk::KDialog::mainWidget ()
获取主内容区Widget KWindowButtonBar * kdk::KDialog::windowButtonBar ()
windowButtonBar KIconBar * kdk::KDialog::iconBar ()
iconBar bool kdk::KDialog::eventFilter (QObject *target, QEvent *event) override
void kdk::KDialog::changeTheme ()
void kdk::KDialog::changeIconStyle ()
QBoxLayout * kdk::KDialog::mainLayout ()
kdk::KInputDialog::KInputDialog (QWidget *parent=nullptr)
void kdk::KInputDialog::setInputMode (InputMode mode)
设置输入模式 InputMode kdk::KInputDialog::inputMode () const
返回输入模式 void kdk::KInputDialog::setLabelText (const QString &amp;text)
设置提示信息 QString kdk::KInputDialog::labelText () const
获取提示信息 void kdk::KInputDialog::setOption (InputDialogOption option, bool on=true)
设置option类型 bool kdk::KInputDialog::testOption (InputDialogOption option) const
返回是否设置了option类型 void kdk::KInputDialog::setOptions (InputDialogOptions options)
设置options类型 InputDialogOptions kdk::KInputDialog::options () const
返回options类型 void kdk::KInputDialog::setTextValue (const QString &amp;text)
设置文本值 QString kdk::KInputDialog::textValue () const
获取当前文本值 void kdk::KInputDialog::setTextEchoMode (QLineEdit::EchoMode mode)
设置保存文本值的回声模式 QLineEdit::EchoMode QLineEdit::EchoMode kdk::KInputDialog::textEchoMode () const
返回保存文本值的回声模式 void kdk::KInputDialog::setComboBoxEditable (bool editable)
设置输入对话框中使用的组合框是否可编辑 bool kdk::KInputDialog::isComboBoxEditable () const
返回输入对话框中使用的组合框是否可编辑 void kdk::KInputDialog::setComboBoxItems (const QStringList &amp;items)
设置输入对话框组合框中使用的项目 QStringList kdk::KInputDialog::comboBoxItems () const
返回输入对话框组合框中使用的项目 void kdk::KInputDialog::setIntValue (int value)
设置int类型值 int kdk::KInputDialog::intValue () const
获取int类型值 void kdk::KInputDialog::setIntMinimum (int min)
设置int类型最小值 int kdk::KInputDialog::intMinimum () const
获取int类型最小值 void kdk::KInputDialog::setIntMaximum (int max)
设置int类型最大值 int kdk::KInputDialog::intMaximum () const
获取int类型最大值 void kdk::KInputDialog::setIntRange (int min, int max)
设置int类型值范围 void kdk::KInputDialog::setIntStep (int step)
设置步长 int kdk::KInputDialog::intStep () const
获取int类型步长 void kdk::KInputDialog::setDoubleValue (double value)
设置double类型值 double kdk::KInputDialog::doubleValue () const
获取double类型值 void kdk::KInputDialog::setDoubleMinimum (double min)
设置double类型最小值 double kdk::KInputDialog::doubleMinimum () const
获取double类型最小值 void kdk::KInputDialog::setDoubleMaximum (double max)
设置double类型最大值 double kdk::KInputDialog::doubleMaximum () const
获取double类型最大值 void kdk::KInputDialog::setDoubleRange (double min, double max)
设置double类型值范围 void kdk::KInputDialog::setDoubleDecimals (int decimals)
以小数为单位设置双自旋盒的精度 int kdk::KInputDialog::doubleDecimals () const
获取双自旋盒的精度 void kdk::KInputDialog::setOkButtonText (const QString &amp;text)
设置OK按钮的文本 QString kdk::KInputDialog::okButtonText () const
获取OK按钮的文本 void kdk::KInputDialog::setCancelButtonText (const QString &amp;text)
设置cancel按钮的文本 QString kdk::KInputDialog::cancelButtonText () const
获取cancel按钮的文本 void kdk::KInputDialog::open (QObject *receiver, const char *member)
将对话框显示为窗口模式对话框，并立即返回。 QSize kdk::KInputDialog::minimumSizeHint () const override
获取部件的推荐最小尺寸 QSize kdk::KInputDialog::sizeHint () const override
获取保存部件的推荐尺寸 void kdk::KInputDialog::setVisible (bool visible) override
设置窗口部件是否可见 QString kdk::KInputDialog::placeholderText () const
获取背景提示文本 void kdk::KInputDialog::setPlaceholderText (const QString &amp;)
设置背景提示文本 static QString kdk::KInputDialog::getText (QWidget *parent, const QString &amp;label, QLineEdit::EchoMode echo=QLineEdit::Normal, const QString &amp;text=QString(), bool *ok=nullptr, Qt::WindowFlags flags=Qt::WindowFlags(), Qt::InputMethodHints inputMethodHints=Qt::ImhNone)
静态便利函数，用于从用户处获取单行字符串。 static QString kdk::KInputDialog::getMultiLineText (QWidget *parent, const QString &amp;label, const QString &amp;text=QString(), bool *ok=nullptr, Qt::WindowFlags flags=Qt::WindowFlags(), Qt::InputMethodHints inputMethodHints=Qt::ImhNone)
静态便利函数，用于从用户处获取多行字符串。 static QString kdk::KInputDialog::getItem (QWidget *parent, const QString &amp;label, const QStringList &amp;items, int current=0, bool editable=true, bool *ok=nullptr, Qt::WindowFlags flags=Qt::WindowFlags(), Qt::InputMethodHints inputMethodHints=Qt::ImhNone)
静态便利函数，用于让用户从字符串列表中选择一个项目。 static int kdk::KInputDialog::getInt (QWidget *parent, const QString &amp;label, int value=0, int minValue=-2147483647, int maxValue=2147483647, int step=1, bool *ok=nullptr, Qt::WindowFlags flags=Qt::WindowFlags())
静态便利函数，用于从用户处获取整数输入值。 static double kdk::KInputDialog::getDouble (QWidget *parent, const QString &amp;label, double value=0, double minValue=-2147483647, double maxValue=2147483647, int decimals=1, bool *ok=nullptr, Qt::WindowFlags flags=Qt::WindowFlags())
静态便利函数，用于从用户处获取浮点数。 void kdk::KInputDialog::setDoubleStep (double step)
设置doubel类型步长 double kdk::KInputDialog::doubleStep () const
获取doubel类型步长 void kdk::KInputDialog::done (int result) override
void kdk::KInputDialog::changeTheme ()
kdk::KProgressDialog::KProgressDialog (QWidget *parent=nullptr)
kdk::KProgressDialog::KProgressDialog (const QString &amp;labelText, const QString &amp;cancelButtonText='cancel', int minimum=0, int maximum=100, QWidget *parent=nullptr)
void kdk::KProgressDialog::setLabel (QLabel *label)
设置提示文字 void kdk::KProgressDialog::setCancelButton (QPushButton *button)
设置取消按钮 void kdk::KProgressDialog::setBar (QProgressBar *bar)
设置进度条 void kdk::KProgressDialog::setSuffix (const QString &amp;suffix)
设置detail的后缀 void kdk::KProgressDialog::setSuffix (const QString &amp;numerator, const QString &amp;denominator)
void kdk::KProgressDialog::setSpeed (const float &amp;speed)
void kdk::KProgressDialog::setShowDetail (bool flag)
设置是否显示详细信息 int kdk::KProgressDialog::minimum () const
返回最小值 int kdk::KProgressDialog::maximum () const
返回最大值 int kdk::KProgressDialog::value () const
返回当前值 QString kdk::KProgressDialog::labelText () const
返回提示内容 void kdk::KProgressDialog::setAutoReset (bool reset)
设置自动重置 bool kdk::KProgressDialog::autoReset () const
返回是否自动重置 void kdk::KProgressDialog::setAutoClose (bool close)
设置是否自动关闭对话框 bool kdk::KProgressDialog::autoClose () const
返回是否自动关闭对话框 QProgressBar * kdk::KProgressDialog::progressBar ()
获取进度条 void kdk::KProgressDialog::setBarType (const BarType &amp;type)
void kdk::KProgressDialog::addButton (QPushButton *button)
void kdk::KProgressDialog::removeButton (QPushButton *button)
BarType kdk::KProgressDialog::myType ()
void kdk::KProgressDialog::changeTheme ()
kdk::KUninstallDialog::KUninstallDialog (QString appName, QString appVersion, QWidget *parent=nullptr)
QLabel * kdk::KUninstallDialog::debAppNameLabel ()
debAppNameLabel QLabel * kdk::KUninstallDialog::debNameLabel ()
包名Label QLabel * kdk::KUninstallDialog::debIconLabel ()
包IconLabel QLabel * kdk::KUninstallDialog::debVersionLabel ()
包版本Label QPushButton * kdk::KUninstallDialog::uninstallButtton ()
卸载按钮 void kdk::KUninstallDialog::changeTheme ()</code></pre><h3>Signals</h3><pre><code>void kdk::KInputDialog::textValueChanged (const QString &amp;text)
void kdk::KInputDialog::textValueSelected (const QString &amp;text)
void kdk::KInputDialog::intValueChanged (int value)
void kdk::KInputDialog::intValueSelected (int value)
void kdk::KInputDialog::doubleValueChanged (double value)
void kdk::KInputDialog::doubleValueSelected (double value)
void kdk::KProgressDialog::canceled ()</code></pre><h3>Public Slots</h3><p>void kdk::KProgressDialog::cancel () 取消进度条 void kdk::KProgressDialog::reset () 重置进度条 void kdk::KProgressDialog::setMaximum (int maximum) 设置最大值 void kdk::KProgressDialog::setMinimum (int minimum) 设置最小值 void kdk::KProgressDialog::setRange (int minimum, int maximum) 设置范围 void kdk::KProgressDialog::setValue (int progress) 设置当前值 void kdk::KProgressDialog::setLabelText (const QString &amp;text) 设置提示内容 void kdk::KProgressDialog::setCancelButtonText (const QString &amp;text) 设置取消按钮内容 void kdk::KProgressDialog::setSubContent (const QString &amp;text) 设置次级内容</p><h2>Detailed Description</h2>
<p>{</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>kdk::BarType</b></h3>
<p>支持三种样式</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h2>Function Documentation</h2> <h3>QString kdk::KAboutDialog::appName ()</h3>
<p>获取应用程序名称</p>
<p><b>Returns</b></p>  <h3>bool kdk::KAboutDialog::AppPrivacyLabelIsVisible ()</h3>
<p>返回隐私按钮是否可见</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3>QString kdk::KAboutDialog::appSupport ()</h3>
<p>获取服务与支持邮箱</p>
<p><b>Returns</b></p>  <h3>QString kdk::KAboutDialog::appVersion ()</h3>
<p>获取应用程序版本号</p>
<p><b>Returns</b></p>  <h3>bool kdk::KProgressDialog::autoClose () const</h3>
<p>返回是否自动关闭对话框</p>
<p><b>Returns</b></p>  <h3>bool kdk::KProgressDialog::autoReset () const</h3>
<p>返回是否自动重置</p>
<p><b>Returns</b></p>  <h3>QString kdk::KAboutDialog::bodyText ()</h3>
<p>获取具体的说明内容</p>
<p><b>Returns</b></p>  <h3>QString kdk::KInputDialog::cancelButtonText () const</h3>
<p>获取cancel按钮的文本</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KDialog::closeButton ()</h3>
<p>获取关闭按钮</p>
<p><b>Returns</b></p>  <h3>QStringList kdk::KInputDialog::comboBoxItems () const</h3>
<p>返回输入对话框组合框中使用的项目</p>
<p><b>Returns</b></p>
<p>QStringList</p> <h3>QLabel * kdk::KUninstallDialog::debAppNameLabel ()</h3>
<p>debAppNameLabel</p>
<p><b>Returns</b></p>  <h3>QLabel * kdk::KUninstallDialog::debIconLabel ()</h3>
<p>包IconLabel</p>
<p><b>Returns</b></p>  <h3>QLabel * kdk::KUninstallDialog::debNameLabel ()</h3>
<p>包名Label</p>
<p><b>Returns</b></p>  <h3>QLabel * kdk::KUninstallDialog::debVersionLabel ()</h3>
<p>包版本Label</p>
<p><b>Returns</b></p>  <h3>int kdk::KInputDialog::doubleDecimals () const</h3>
<p>获取双自旋盒的精度</p>
<p><b>Returns</b></p>
<p>int</p> <h3>double kdk::KInputDialog::doubleMaximum () const</h3>
<p>获取double类型最大值</p>
<p><b>Returns</b></p>
<p>double</p> <h3>double kdk::KInputDialog::doubleMinimum () const</h3>
<p>获取double类型最小值</p>
<p><b>Returns</b></p>
<p>double</p> <h3>double kdk::KInputDialog::doubleStep () const</h3>
<p>获取doubel类型步长</p>
<p><b>Returns</b></p>
<p>double</p> <h3>double kdk::KInputDialog::doubleValue () const</h3>
<p>获取double类型值</p>
<p><b>Returns</b></p>
<p>double</p> <h3>static double kdk::KInputDialog::getDouble (QWidget * parent, const QString &amp; label, double value = 0<b>, double minValue = -2147483647</b>, double maxValue = 2147483647<b>, int decimals = 1</b>, bool * ok = nullptr<b>, Qt::WindowFlags flags = Qt::WindowFlags()</b>) [static]<b></b></h3>
<p>静态便利函数，用于从用户处获取浮点数。</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>label</i>
<br/>
<i>value</i>
<br/>
<i>minValue</i>
<br/>
<i>maxValue</i>
<br/>
<i>decimals</i>
<br/>
<i>ok</i>
<br/>
<i>flags</i></p>
<p><b>Returns</b></p>
 <h3>static int kdk::KInputDialog::getInt (QWidget * parent, const QString &amp; label, int value = 0<b>, int minValue = -2147483647</b>, int maxValue = 2147483647<b>, int step = 1</b>, bool * ok = nullptr<b>, Qt::WindowFlags flags = Qt::WindowFlags()</b>) [static]<b></b></h3>
<p>静态便利函数，用于从用户处获取整数输入值。</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>label</i>
<br/>
<i>value</i>
<br/>
<i>minValue</i>
<br/>
<i>maxValue</i>
<br/>
<i>step</i>
<br/>
<i>ok</i>
<br/>
<i>flags</i></p>
<p><b>Returns</b></p>
 <h3>static QString kdk::KInputDialog::getItem (QWidget * parent, const QString &amp; label, const QStringList &amp; items, int current = 0<b>, bool editable = true</b>, bool * ok = nullptr<b>, Qt::WindowFlags flags = Qt::WindowFlags()</b>, Qt::InputMethodHints inputMethodHints = Qt::ImhNone<b>) [static]</b></h3>
<p>静态便利函数，用于让用户从字符串列表中选择一个项目。</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>label</i>
<br/>
<i>items</i>
<br/>
<i>current</i>
<br/>
<i>editable</i>
<br/>
<i>ok</i>
<br/>
<i>flags</i>
<br/>
<i>inputMethodHints</i></p>
<p><b>Returns</b></p>
 <h3>static QString kdk::KInputDialog::getMultiLineText (QWidget * parent, const QString &amp; label, const QString &amp; text = QString()<b>, bool * ok = nullptr</b>, Qt::WindowFlags flags = Qt::WindowFlags()<b>, Qt::InputMethodHints inputMethodHints = Qt::ImhNone</b>) [static]<b></b></h3>
<p>静态便利函数，用于从用户处获取多行字符串。</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>label</i>
<br/>
<i>text</i>
<br/>
<i>ok</i>
<br/>
<i>flags</i>
<br/>
<i>inputMethodHints</i></p>
<p><b>Returns</b></p>
 <h3>static QString kdk::KInputDialog::getText (QWidget * parent, const QString &amp; label, QLineEdit::EchoMode echo = QLineEdit::Normal<b>, const QString &amp; text = QString()</b>, bool * ok = nullptr<b>, Qt::WindowFlags flags = Qt::WindowFlags()</b>, Qt::InputMethodHints inputMethodHints = Qt::ImhNone<b>) [static]</b></h3>
<p>静态便利函数，用于从用户处获取单行字符串。</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>label</i>
<br/>
<i>echo</i>
<br/>
<i>text</i>
<br/>
<i>ok</i>
<br/>
<i>flags</i>
<br/>
<i>inputMethodHints</i></p>
<p><b>Returns</b></p>
 <h3><b>KIconBar</b> * kdk::KDialog::iconBar ()</h3>
<p>iconBar</p>
<p><b>Returns</b></p>
<p>@2.5.2.0</p> <h3>InputMode kdk::KInputDialog::inputMode () const</h3>
<p>返回输入模式</p>
<p><b>Returns</b></p>
<p>InputMode</p> <h3>int kdk::KInputDialog::intMaximum () const</h3>
<p>获取int类型最大值</p>
<p><b>Returns</b></p>
<p>int</p> <h3>int kdk::KInputDialog::intMinimum () const</h3>
<p>获取int类型最小值</p>
<p><b>Returns</b></p>
<p>int</p> <h3>int kdk::KInputDialog::intStep () const</h3>
<p>获取int类型步长</p>
<p><b>Returns</b></p>
<p>int</p> <h3>int kdk::KInputDialog::intValue () const</h3>
<p>获取int类型值</p>
<p><b>Returns</b></p>
<p>int</p> <h3>bool kdk::KInputDialog::isComboBoxEditable () const</h3>
<p>返回输入对话框中使用的组合框是否可编辑</p>
<p><b>Returns</b></p>
<p>bool</p> <h3>QString kdk::KInputDialog::labelText () const</h3>
<p>获取提示信息</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>QString kdk::KProgressDialog::labelText () const</h3>
<p>返回提示内容</p>
<p><b>Returns</b></p>  <h3>QWidget * kdk::KDialog::mainWidget ()</h3>
<p>获取主内容区Widget</p>
<p><b>Returns</b></p>  <h3>int kdk::KProgressDialog::maximum () const</h3>
<p>返回最大值</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KDialog::maximumButton ()</h3>
<p>获取最大化按钮</p>
<p><b>Returns</b></p>  <h3><b>KMenuButton</b> * kdk::KDialog::menuButton ()</h3>
<p>获取下拉菜单按钮</p>
<p><b>Returns</b></p>  <h3>int kdk::KProgressDialog::minimum () const</h3>
<p>返回最小值</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KDialog::minimumButton ()</h3>
<p>获取最小化按钮</p>
<p><b>Returns</b></p>  <h3>QSize kdk::KInputDialog::minimumSizeHint () const [override]<b></b></h3>
<p>获取部件的推荐最小尺寸</p>
<p><b>Returns</b></p>
<p>QSize</p> <h3>QString kdk::KInputDialog::okButtonText () const</h3>
<p>获取OK按钮的文本</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>void kdk::KInputDialog::open (QObject * receiver, const char * member)</h3>
<p>将对话框显示为窗口模式对话框，并立即返回。</p>
<p><b>Parameters</b></p>
<p><i>receiver</i>
<br/>
<i>member</i></p> <h3>InputDialogOptions kdk::KInputDialog::options () const</h3>
<p>返回options类型</p>
<p><b>Returns</b></p>
<p>InputDialogOptions</p> <h3>QString kdk::KInputDialog::placeholderText () const</h3>
<p>获取背景提示文本</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3>QProgressBar * kdk::KProgressDialog::progressBar ()</h3>
<p>获取进度条</p>
<p><b>Returns</b></p>  <h3>void kdk::KAboutDialog::setAppIcon (const QIcon &amp; icon)</h3>
<p>设置应用程序图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KAboutDialog::setAppName (const QString &amp; appName)</h3>
<p>设置应用程序名称</p>
<p><b>Parameters</b></p>
<p><i>appName</i></p> <h3>void kdk::KAboutDialog::setAppPrivacyLabelVisible (bool flag)</h3>
<p>设置隐私按钮是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KAboutDialog::setAppSupport (const QString &amp; appSupport)</h3>
<p>设置服务与支持邮箱，有默认缺省</p>
<p><b>Parameters</b></p>
<p><i>appSupport</i></p> <h3>void kdk::KAboutDialog::setAppVersion (const QString &amp; appVersion)</h3>
<p>设置应用程序版本号</p>
<p><b>Parameters</b></p>
<p><i>appVersion</i></p> <h3>void kdk::KProgressDialog::setAutoClose (bool close)</h3>
<p>设置是否自动关闭对话框</p>
<p><b>Parameters</b></p>
<p><i>close</i></p> <h3>void kdk::KProgressDialog::setAutoReset (bool reset)</h3>
<p>设置自动重置</p>
<p><b>Parameters</b></p>
<p><i>reset</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>void kdk::KProgressDialog::setBar (QProgressBar * bar)</h3>
<p>设置进度条</p>
<p><b>Parameters</b></p>
<p><i>bar</i></p> <h3>void kdk::KAboutDialog::setBodyText (const QString &amp; bodyText)</h3>
<p>设置具体的说明内容</p>
<p><b>Parameters</b></p>
<p><i>bodyText</i></p> <h3>void kdk::KAboutDialog::setBodyTextVisiable (bool flag)</h3>
<p>设置是否显示说明内容,应设计要求，1.2.0.9中不再显示说明内容</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KProgressDialog::setCancelButton (QPushButton * button)</h3>
<p>设置取消按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>void kdk::KInputDialog::setCancelButtonText (const QString &amp; text)</h3>
<p>设置cancel按钮的文本</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KInputDialog::setComboBoxEditable (bool editable)</h3>
<p>设置输入对话框中使用的组合框是否可编辑</p>
<p><b>Parameters</b></p>
<p><i>editable</i></p> <h3>void kdk::KInputDialog::setComboBoxItems (const QStringList &amp; items)</h3>
<p>设置输入对话框组合框中使用的项目</p>
<p><b>Parameters</b></p>
<p><i>items</i></p> <h3>void kdk::KInputDialog::setDoubleDecimals (int decimals)</h3>
<p>以小数为单位设置双自旋盒的精度</p>
<p><b>Parameters</b></p>
<p><i>decimals</i></p> <h3>void kdk::KInputDialog::setDoubleMaximum (double max)</h3>
<p>设置double类型最大值</p>
<p><b>Parameters</b></p>
<p><i>max</i></p> <h3>void kdk::KInputDialog::setDoubleMinimum (double min)</h3>
<p>设置double类型最小值</p>
<p><b>Parameters</b></p>
<p><i>min</i></p> <h3>void kdk::KInputDialog::setDoubleRange (double min, double max)</h3>
<p>设置double类型值范围</p>
<p><b>Parameters</b></p>
<p><i>min</i>
<br/>
<i>max</i></p> <h3>void kdk::KInputDialog::setDoubleStep (double step)</h3>
<p>设置doubel类型步长</p>
<p><b>Parameters</b></p>
<p><i>step</i></p> <h3>void kdk::KInputDialog::setDoubleValue (double value)</h3>
<p>设置double类型值</p>
<p><b>Parameters</b></p>
<p><i>value</i></p> <h3>void kdk::KInputDialog::setInputMode (InputMode mode)</h3>
<p>设置输入模式</p>
<p><b>Parameters</b></p>
<p><i>mode</i></p> <h3>void kdk::KInputDialog::setIntMaximum (int max)</h3>
<p>设置int类型最大值</p>
<p><b>Parameters</b></p>
<p><i>max</i></p> <h3>void kdk::KInputDialog::setIntMinimum (int min)</h3>
<p>设置int类型最小值</p>
<p><b>Parameters</b></p>
<p><i>min</i></p> <h3>void kdk::KInputDialog::setIntRange (int min, int max)</h3>
<p>设置int类型值范围</p>
<p><b>Parameters</b></p>
<p><i>min</i>
<br/>
<i>max</i></p> <h3>void kdk::KInputDialog::setIntStep (int step)</h3>
<p>设置步长</p>
<p><b>Parameters</b></p>
<p><i>step</i></p> <h3>void kdk::KInputDialog::setIntValue (int value)</h3>
<p>设置int类型值</p>
<p><b>Parameters</b></p>
<p><i>value</i></p> <h3>void kdk::KProgressDialog::setLabel (QLabel * label)</h3>
<p>设置提示文字</p>
<p><b>Parameters</b></p>
<p><i>label</i></p> <h3>void kdk::KInputDialog::setLabelText (const QString &amp; text)</h3>
<p>设置提示信息</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KInputDialog::setOkButtonText (const QString &amp; text)</h3>
<p>设置OK按钮的文本</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KInputDialog::setOption (InputDialogOption option, bool on = true<i>)</i></h3>
<p>设置option类型</p>
<p><b>Parameters</b></p>
<p><i>option</i>
<br/>
<i>on</i></p> <h3>void kdk::KInputDialog::setOptions (InputDialogOptions options)</h3>
<p>设置options类型</p>
<p><b>Parameters</b></p>
<p><i>options</i></p> <h3>void kdk::KInputDialog::setPlaceholderText (const QString &amp;)</h3>
<p>设置背景提示文本</p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KProgressDialog::setShowDetail (bool flag)</h3>
<p>设置是否显示详细信息</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>void kdk::KProgressDialog::setSuffix (const QString &amp; suffix)</h3>
<p>设置detail的后缀</p>
<p><b>Parameters</b></p>
<p><i>suffix</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>void kdk::KInputDialog::setTextEchoMode (QLineEdit::EchoMode mode)</h3>
<p>设置保存文本值的回声模式 QLineEdit::EchoMode</p>
<p><b>Parameters</b></p>
<p><i>mode</i></p> <h3>void kdk::KInputDialog::setTextValue (const QString &amp; text)</h3>
<p>设置文本值</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KInputDialog::setVisible (bool visible) [override]<i></i></h3>
<p>设置窗口部件是否可见</p>
<p><b>Parameters</b></p>
<p><i>visible</i></p> <h3>void kdk::KDialog::setWindowIcon (const QIcon &amp; icon)</h3>
<p>设置对话框图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>void kdk::KDialog::setWindowIcon (const QString &amp; iconName)</h3>
<p>设置对话框图标</p>
<p><b>Parameters</b></p>
<p><i>iconName</i></p> <h3>void kdk::KDialog::setWindowTitle (const QString &amp;)</h3>
<p>设置对话框标题名称</p>
<p><b>Parameters</b></p>
<p><i>widgetName</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>QSize kdk::KInputDialog::sizeHint () const [override]<b></b></h3>
<p>获取保存部件的推荐尺寸</p>
<p><b>Returns</b></p>  <h3>bool kdk::KInputDialog::testOption (InputDialogOption option) const</h3>
<p>返回是否设置了option类型</p>
<p><b>Parameters</b></p>
<p><i>option</i></p>
<p><b>Returns</b></p>
<p>bool</p> <h3>QLineEdit::EchoMode kdk::KInputDialog::textEchoMode () const</h3>
<p>返回保存文本值的回声模式</p>
<p><b>Returns</b></p>
<p>QLineEdit::EchoMode</p> <h3>QString kdk::KInputDialog::textValue () const</h3>
<p>获取当前文本值</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>QPushButton * kdk::KUninstallDialog::uninstallButtton ()</h3>
<p>卸载按钮</p>
<p><b>Returns</b></p>  <h3>int kdk::KProgressDialog::value () const</h3>
<p>返回当前值</p>
<p><b>Returns</b></p>  <h3><b>KWindowButtonBar</b> * kdk::KDialog::windowButtonBar ()</h3>
<p>windowButtonBar</p>
<p><b>Returns</b></p>
<p>@2.5.2.0</p> <h2>Public Slots</h2> <h3>void kdk::KProgressDialog::setCancelButtonText (const QString &amp; text) [slot]<b></b></h3>
<p>设置取消按钮内容</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KProgressDialog::setLabelText (const QString &amp; text) [slot]<i></i></h3>
<p>设置提示内容</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KProgressDialog::setMaximum (int maximum) [slot]<i></i></h3>
<p>设置最大值</p>
<p><b>Parameters</b></p>
<p><i>maximum</i></p> <h3>void kdk::KProgressDialog::setMinimum (int minimum) [slot]<i></i></h3>
<p>设置最小值</p>
<p><b>Parameters</b></p>
<p><i>minimum</i></p> <h3>void kdk::KProgressDialog::setRange (int minimum, int maximum) [slot]<i></i></h3>
<p>设置范围</p>
<p><b>Parameters</b></p>
<p><i>minimum</i>
<br/>
<i>maximum</i></p> <h3>void kdk::KProgressDialog::setSubContent (const QString &amp; text) [slot]<i></i></h3>
<p>设置次级内容</p>
<p><b>Parameters</b></p>
<p><i>text</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h3>void kdk::KProgressDialog::setValue (int progress) [slot]<b></b></h3>
<p>设置当前值</p>
<p><b>Parameters</b></p>
<p><i>progress</i></p>
<p><b>Examples</b> <br/> <b>testprogressdialog/widget.cpp</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
