---
title: "git-sh-i18n--envsubst(1)"
name: "git-sh-i18n--envsubst"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-sh-i18n--envsubst/"
description: "git-sh-i18n--envsubst – Git's own envsubst(1) for i18n fallbacks"
---

<p>git-sh-i18n--envsubst – Git's own <a href="/docs/linux/man/1-envsubst/">envsubst</a>(1) for i18n fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>eval_gettext () {
        printf "%s" "$1" | (
                export PATH $(git sh-i18n--envsubst --variables "$1");
                git sh-i18n--envsubst "$1"
        )
}</code></pre><h2>DESCRIPTION</h2>
<p>This is not a command the end user would want to run. Ever. This documentation is meant for people who are studying the plumbing scripts and/or are writing new ones.</p>
<p><i>git sh-i18n--envsubst</i> is Git’s stripped-down copy of the GNU <b>envsubst</b>(<b>1</b>) program that comes with the GNU gettext package. It’s used internally by <b><a href="/docs/linux/man/1-git-sh-i18n/">git-sh-i18n</a></b>(1) to interpolate the variables passed to the <b>eval_gettext</b> function.</p>
<p>No promises are made about the interface, or that this program won’t disappear without warning in the next version of Git. Don’t use it.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
