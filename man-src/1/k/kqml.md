---
title: "kqml(1)"
name: "kqml"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kqml/"
description: "kqml – QML Runtime with KLocalizedContext"
---

<p>kqml – QML Runtime with KLocalizedContext</p> <h2>SYNOPSIS</h2>
<pre><code>kqml [-v, --version] [-h, --help] [-d, --domaindomain] [files...] [-- args...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kqml</b> is a QML runtime with initialized KLocalizedContext.</p>
<p>Unlike the qml tool that comes with qt-declarative package, kqml initializes KLocalizedContext that allows testing real-world applications and scratch files with i18n calls throughout their code and imported libraries.</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b></p>
<p>Displays version information.</p>
<p><b>-d</b>, <b>--domain</b> <i>domain</i></p>
<p>The main localization domain.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Displays this help.</p>
<p><i>files</i>...</p>
<p>Any number of QML files can be loaded. They will share the same engine.</p>
<p><i>args</i>...</p>
<p>Arguments after '<b>--</b>' are ignored, but passed through to the application.arguments variable in QML.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/plasma-desktop</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/plasma-desktop</i>).</p> <h2>AUTHORS</h2>
<p><b>kqml</b> was written by ivan tkachenko &lt;me@raitjas.tk&gt;.</p>
