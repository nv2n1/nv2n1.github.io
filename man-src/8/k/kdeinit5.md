---
title: "kdeinit5(8)"
name: "kdeinit5"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kdeinit5/"
description: "kdeinit5 – Launcher for applications built with kdeinit support, and for KIO slaves."
---

<p>kdeinit5 – Launcher for applications built with kdeinit support, and for KIO slaves.</p> <h2>SYNOPSIS</h2>
<pre><code>kdeinit5 [--help] [[--no-fork] | [--no-kded] | [--suicide]] [[+programs] | [programs]]</code></pre><h2>DESCRIPTION</h2>
<p>kdeinit5 is a process launcher somewhat similar to the famous <b>init</b> used for booting UNIX. It executes KDE programs and kdeinit loadable modules (KLMs) starting them more efficiently.</p>
<p>Using kdeinit5 to launch KDE applications makes starting a typical KDE application a couple times faster and reduces memory consumption by a substantial amount.</p>
<p>kdeinit5 is linked against all libraries a standard KDE application needs. With this technique, starting an application becomes much faster because now only the application itself needs to be linked whereas otherwise both the application as well as all the libraries it uses need to be linked.</p> <h2>DISADVANTAGES</h2>
<p>The process name of applications started via kdeinit5 is &quot;kdeinit5&quot;. This problem can be corrected to a degree by changing the application name as shown by <b>ps</b>. However, applications like <b>killall</b> will only see kdeinit5 as the process name. To workaround this, use <b>kdekillall</b> (from kdesdk/scripts) for applications started via kdeinit5.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help about options</p>
<p><b>--no-fork</b></p>
<p>Do not fork, i.e. do not exit until all the executed programs ends</p>
<p><b>--no-kded</b></p>
<p>Do not start kded</p>
<p><b>--suicide</b></p>
<p>Terminate when no KDE applications are left running</p>
<p><b>+programs</b></p>
<p>runs the programs handling requests</p>
<p><b>programs</b></p>
<p>runs the programs without handling requests</p> <h2>USAGE</h2>
<p>A standard way to run this program is by simply specifying the following command at the prompt <b></b><b>kdeinit5</b><b> program</b> or <b></b><b>kdeinit5</b><b> +program </b></p> <h2>FILES</h2>
<p>/tmp/kde-$USER/kdeinit5_$INSTANCE</p>
<p>...</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>$<b>HOME</b></p>
<p>Specifies the home directory of the current user</p>
<p>$<b>KDE_HOME_READONLY</b></p>
<p>Specifies if the home directory of the current user is read only</p>
<p>$<b>KDE_IS_PRELINKED</b></p>
<p>If set, tells kdeinit5 that the KDE programs are pre-linked.</p><p>(Prelinking is a process that allows you to speed up the process of dynamic linking.)</p> <p>$<b>KDE_DISPLAY</b></p>
<p>If set, tells kdeinit5 that it is running on a KDE desktop.</p> <h2>SEE ALSO</h2>
<p>kded5, kdekillall</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>AUTHORS</h2>
<p><b>Waldo Bastian</b> &lt;bastian@kde.org&gt;</p>
<p>Author.</p>
<p><b>Mario Weilguni</b> &lt;mweilguni@sime.com&gt;</p>
<p>Author.</p>
<p><b>Lubos Lunak</b> &lt;l.lunak@kde.org&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>http://bugs.kde.org</p>
