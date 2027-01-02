---
title: "scim(1)"
name: "scim"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scim/"
description: "scim – smart common input method"
---

<p>scim – smart common input method</p> <h2>SYNOPSIS</h2>
<pre><code>scim -l
scim [-c config] [-e|-ne engine] [-f frontend] [--no-socket] [-d]
scim -h</code></pre><h2>DESCRIPTION</h2>
<p>Smart common input method (SCIM) is a platform for input methods. Input methods are useful for users who need to input characters that can't be represented by the keys or key combinations on the keyboard, and it's essential for languages that use ideograms, such as Chinese, Japanese and Korean (CJK), as their alphabets contain hundreds or thousands of characters.</p>
<p>This is the main program of SCIM platform. It can be used to invoke the input method as well as list available input method modules.</p> <h2>OPTIONS</h2>
<p>Most options have both a short version and a long version, and they take the same arguments.</p>
<dl> 
<dt><b>-c</b> | <b>--config</b> <i>module</i></dt> 
<dd>Use specified Config module.</dd> 
<dt><b>-d</b> | <b>--daemon</b></dt> 
<dd>Run as a daemon. The program will exit and leave a daemon in the background if invoked with this option.</dd> 
<dt><b>-e</b> | <b>--engines</b> <i>module</i>[,<i>module</i>]...</dt> 
<dd>Use specified IMEngine modules. Only the named module(s) will be loaded, separate module names with comma.</dd> 
<dt><b>-ne</b> | <b>--no-engines</b> <i>module</i>[,<i>module</i>]...</dt> 
<dd>Use all IMEngine modules except specified ones. All modules except the named one(s) will be loaded, separate module names with comma.</dd> 
<dt><b>-f</b> | <b>--frontend</b> <i>module</i></dt> 
<dd>Use specified FrontEnd module.</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>Print the version number and list all the available modules, categorized in three groups — FrontEnd, Config and IMEngine.</dd> 
<dt><b>--no-socket</b></dt> 
<dd>Do not start a socket FrondEnd module.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XMODIFIERS</b></dt> 
<dd>Should be set to &quot;@im=SCIM&quot;. Note that <b>XMODIFIERS</b> is case sensitive, and <b>scim</b> need uppercase. If you set it to lowercase, there will be no error message but <b>scim</b> won't work.</dd> 
<dt><b>GTK_IM_MODULE</b></dt> 
<dd>GTK+ applications can use many different modules to connect with input methods, and SCIM can work in two different modes to provide input methods to GTK+ with two different modules. One is XIM mode, using the &quot;xim&quot; GTK IM module from GTK+ itself. The other is GTK IM mode, using the &quot;scim&quot; GTK IM module provided by SCIM platform. The environment variable <b>GTK_IM_MODULE</b> is used by GTK+ to specify which GTK IM module the application should use, to use SCIM's two modes, set <b>GTK_IM_MODULE</b> to &quot;xim&quot; or &quot;scim&quot; accordingly.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To use <b>scim</b> in XIM mode, execute the following commands in an X terminal (assuming Bourne style shell):</p>
<p><b>XMODIFIERS=&quot;@im=SCIM&quot;</b>
<br/>
<b>export XMODIFIERS</b>
<br/>
<b>GTK_IM_MODULE=&quot;xim&quot;</b>
<br/>
<b>export GTK_IM_MODULE</b>
<br/>
<b>scim -d</b>
<br/>
&lt;<i>program</i>&gt;
</p><p>Now you can press Ctrl-space to activate <b>scim</b> in the program you just started from X terminal. To avoid the inconvenience of having to start the program from X terminal, make sure you set <b>XMODIFIERS</b> and <b>GTK_IM_MODULE</b> before starting your X session.</p><p>To use <b>scim</b> in GTK IM mode, just start any GTK+ application, then right click in the application, choose &quot;Input Methods -&gt; SCIM Input Method&quot; in the pop-up menu, and scim should automatically start. Alternatively, you can use the following commands to set scim as the default GTK IM module (again assuming Bourne style shell):</p>
<p><b>GTK_IM_MODULE=&quot;scim&quot;</b>
<br/>
<b>export GTK_IM_MODULE</b>
<br/>
&lt;<i>gtk-program</i>&gt;</p><p>Here <b>scim</b> will also automatically start when you start your GTK+ program. However, it's still a good idea to start <b>scim</b> explicitly even if you use GTK IM mode, because if only one application is using GTK IM mode, <b>scim</b> will automatically stop when you quit this application. Then when you start a new application, <b>scim</b> will start again, this can cause quite long delay for application start and quit, giving people the impression of &quot;everything slows down when using scim&quot;.</p><p>The following command starts <b>scim</b> in daemon mode, using the simple configure module, Pinyin IM engine module, X11 frontend module:</p>
<p><b>scim -c simple -e pinyin -f x11 --no-socket -d</b></p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/scim/global</i>, <i>/etc/scim/config</i></dt> 
<dd>Configuration file for system wide settings</dd> 
<dt><i>~/.scim/global</i>, <i>~/.scim/config</i></dt> 
<dd>User specific settings</dd>
</dl> <h2>SEE ALSO</h2>
<p>There is a brief English README giving some introduction and tips about SCIM, in <b>Debian</b> system it's installed in <i>/usr/share/doc/scim/</i> and gzipped.</p>
<p><b>Debian</b> users should also read the <i>NEWS.Debian</i> and <i>README.Debian</i> files in <i>/usr/share/doc/scim/</i>. There are also other README files in the same directory about using SCIM on a <b>Debian</b> system.</p> <h2>AUTHOR</h2>
<p>SCIM platform is written by James Su and many other contributors.</p>
<p>This manual page is written by Osamu Aoki and Ming Hua for the <b>Debian</b> system, but hopefully it's also useful for other users. This document is distributed under the same license as the scim software package.</p>
