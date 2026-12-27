---
title: "po-fetch(1)"
name: "po-fetch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po-fetch/"
description: "po-fetch – fetches a set of PO files from a translation project's site"
---

<p>po-fetch – fetches a set of PO files from a translation project's site</p> <h2>SYNOPSIS</h2>
<p>po-fetch [OPTION...] TP DOMAIN</p><p>po-fetch [OPTION...] Weblate BASE-URL PROJECT COMPONENT</p><p>po-fetch [OPTION...] git BASE-URL BRANCH SUBDIR</p><h2>DESCRIPTION</h2>
<p>Fetches a set of PO files, produced by translators, from a translation project's site on the internet, and updates the LINGUAS file accordingly.</p>
<p>The first argument indicates the kind of translation project:</p>
<dl> 
<dt>TP</dt> 
<dd>denotes the Translation Project (translationproject.org).</dd> 
<dt>Weblate</dt> 
<dd>denotes a Weblate instance.</dd> 
<dt>git</dt> 
<dd>denotes a web front-end to a git repository (such as a gitweb instance, a cgit instance, or a GitLab or GitHub or Forgejo instance).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--git</b></dt> 
<dd>Make changes in the git index, to prepare for a git commit.</dd>
</dl>
<p>Output files location:</p>
<p>The PO files and the LINGUAS file are stored in the current directory.</p>
<p>Informative output:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version and authorship information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>po-fetch</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>po-fetch</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info po-fetch</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
