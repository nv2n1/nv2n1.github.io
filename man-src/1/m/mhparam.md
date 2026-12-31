---

title: "mhparam(1)"
name: "mhparam"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhparam/"
description: "mhparam – print nmh profile and context components"
---

<p>mhparam – print nmh profile and context components</p> <h2>SYNOPSIS</h2>
<pre><code>mhparam [-help] [-version] [components] [-all] [-component | -nocomponent] [-debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhparam</b> writes the value of the specified profile component to the standard output, separated by newlines. Component name matching is case-insensitive. If the profile component is not present, the default value (or nothing, if there is no default) is printed.</p>
<p>If the switch <b>-component</b> is given, then the component name is displayed along with the profile components value. This can be disabled with the switch <b>-nocomponent</b>.</p>
<p>If more than one component is specified in the <i>components</i> list, then the switch <b>-component</b> is on by default. If only one component is specified, then the switch <b>-nocomponent</b> is on by default.</p>
<p>If <b>-all</b> is specified, then all components in the nmh profile are displayed and other arguments are ignored.</p>
<p><b>mhparam</b> can provide other information, such as the <b>nmh</b> version identifier, the locations of the nmh <i>bindir</i>, <i>libexecdir</i>, <i>etcdir</i>, and <i>docdir</i> install directories, all <i>proc</i> settings, and the <i>datalocking</i> method described in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5). Information about the configuration of the <b>nmh</b> installation is also available, including the default mail spool locking method. To test whether the configuration includes support for SASL, TLS, <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3), and oauth, the following commands, respectively, will output a non-null string to indicate support:</p>
 <pre>mhparam sasl
mhparam tls
mhparam iconv
mhparam oauth</pre> <p>Conversely, no output means that the specified support is not included. The <b>-debug</b> switch displays all such other information available from <b>mhparam</b>.</p>
<p>Examples:</p>
 <pre>$ mhparam path
Mail
$ mhparam mhlproc
/usr/lib/mh/mhl
$ mhparam -component Path
Path: Mail
$ mhparam AliasFile rmmproc
AliasFile: aliases
rmmproc: rmmproc
$ mhparam -nocomponent AliasFile rmmproc
aliases
rmmproc
$ mhparam path nonexistent context
Path: Mail
context: context
$ mhparam version
nmh-1.8
$ mhparam etcdir
/etc/nmh
$ mhparam libexecdir
/usr/lib/mh
$ mhparam spoollocking
fcntl
$ mhparam datalocking
fcntl
$ mhparam sasl
cyrus_sasl
$ mhparam tls
tls
$ mhparam iconv
iconv
$ mhparam oauth
oauth</pre> <p><b>mhparam</b> is also useful in backquoted operations:</p>
 <pre>$ fgrep cornell.edu `mhpath +`/`mhparam aliasfile`</pre> <h2>EXIT STATUS</h2>
<p>The exit status is zero if all components are found, or one if any are missing.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile
^or $MH~^Rather than the standard profile
^&lt;mh-dir&gt;/context~^The user context
^or $MHCONTEXT~^Rather than the standard context</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^context:~^To determine the context file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5)</p> <h2>DEFAULTS</h2>
<pre>`<b>-nocomponent</b>' if only one component is specified
`<b>-component</b>' if more than one component is specified
`<b>components</b>' defaults to none</pre> <h2>CONTEXT</h2>
<p>None</p>
