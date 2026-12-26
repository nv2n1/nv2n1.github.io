---

title: "git-sh-i18n(1)"
name: "git-sh-i18n"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-sh-i18n/"
description: "git-sh-i18n – Git's i18n setup code for shell scripts"
---

<p>git-sh-i18n – Git's i18n setup code for shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>. "$(git --exec-path)/git-sh-i18n"</code></pre><h2>DESCRIPTION</h2>
<p>This is not a command the end user would want to run. Ever. This documentation is meant for people who are studying the Porcelain-ish scripts and/or are writing new ones.</p>
<p>The 'git sh-i18n scriptlet is designed to be sourced (using .) by Git’s porcelain programs implemented in shell script. It provides wrappers for the GNU <b>gettext</b> and <b>eval_gettext</b> functions accessible through the <b>gettext.sh</b> script, and provides pass-through fallbacks on systems without GNU gettext.</p> <h2>FUNCTIONS</h2>
<p>gettext</p>
<p>Currently a dummy fall-through function implemented as a wrapper around <b>printf</b>(<b>1</b>). Will be replaced by a real gettext implementation in a later version.</p>
<p>eval_gettext</p>
<p>Currently a dummy fall-through function implemented as a wrapper around <b>printf</b>(<b>1</b>) with variables expanded by the <b>git-sh-i18n--envsubst</b>(1) helper. Will be replaced by a real gettext implementation in a later version.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
