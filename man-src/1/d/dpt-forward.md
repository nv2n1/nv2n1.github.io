---
title: "dpt-forward(1)"
name: "dpt-forward"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-forward/"
description: "dpt-forward – Forward a bug or a patch upstream"
---

<p>dpt-forward – Forward a bug or a patch upstream</p> <h2>SYNOPSIS</h2>
<pre><code> dpt forward [option...] path/to/some.patch [bug-number]
 dpt forward [option...] bug-number [path/to/some.patch]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--dist</b> <i>name</i></dt> 
 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Distribution name. Determined from <i>META</i>, the &quot;Name&quot; field in <i>debian/upstream/metadata</i>, the &quot;Homepage&quot; field in <i>debian/control</i> file or the &quot;Source&quot; field in <i>debian/copyright</i>, in that order.</dd> 
<dt><b>--force</b></dt> 
<dd>Normally <b>dpt-forward</b> checks if the bug/patch is already forwarded upstream and aborts if so. With this option, the check is still done, but execution is not aborted and only a warning is issued.</dd> 
<dt><b>--meta</b> <i>file</i></dt> 
<dd>Specifies the location of the <i>META</i> file. Defaults to <i>META.json</i> or <i>META.yml</i> in the current directory, whichever is found first.</dd> 
<dt><b>--mode</b> bug|patch</dt> 
 
<dt><b>-m</b> bug|patch</dt> 
<dd>Mode of operation. Should rarely be needed. <p>Determines the meaning of the arguments. <i>bug</i> means that the first argument is a bug number, and the second argument is a patch file name. <i>patch</i> means the opposite.</p> <p>Determined from the first non-option argument and whether it looks like a bug number or a patch file name.</p> </dd> 
<dt><b>--offline-test</b></dt> 
<dd>All operations that require network are replaced with stubs, allowing for off-line testing.</dd> 
<dt><b>--ticket</b> <i>number</i></dt> 
<dd>If present, the information is submitted to the ticket as an additional comment. <p>If missing, a new ticket is created.</p> </dd> 
<dt><b>--tracker</b> <i>name</i></dt> 
 
<dt><b>-t</b> <i>name</i></dt> 
<dd>Tracker used by the distribution. <b>dpt forward</b> currently supports <b>cpan</b> (&lt;http://rt.cpan.org&gt;) and <b>github</b>. The default is determined from the &quot;resources-&gt;bugtracker-&gt;web&quot; field of <i>META</i>. If that field is not present, <b>cpan</b> is used.</dd> 
<dt><b>--tracker-url</b> <i>url</i></dt> 
 
<dt><b>-u</b> <i>url</i></dt> 
<dd>Tracker URL to submit the information to. Taken from the &quot;resources-&gt;bugtracker-&gt;web&quot; field of <i>META</i> or the &quot;Bug-Database&quot; field in <i>debian/upstream/metadata</i>. Defaults to &quot;https://rt.cpan.org/Public/Dist/Display.html?Name=<i>dist-name</i>&quot; for <b>cpan</b> and is mandatory for <b>github</b>.</dd> 
<dt><b>--use-mail</b></dt> 
<dd>Send bug and patch submissions by e-mail instead of creating an issue or pull request via API. As the resulting ticket URL is not known to <b>dpt forward</b>, it cannot mark patch and bug as forwarded.</dd> 
<dt><b>--mailto</b> <i>address</i></dt> 
<dd>This option sets the e-mail address to forward to. The default is determined from the &quot;resources-&gt;bugtracker-&gt;mailto&quot; field of <i>META</i> or CPAN RT bug address if that field is not present.</dd> 
<dt><b>--fallback</b></dt> 
<dd>Enable fallback to forwarding patches as bug reports when pull requests fail for any reason. Defaults to false.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.pause</dt> 
<dd>Your pause credentials. At least <b>user</b> and <b>password</b> are needed in order to create tickets on rt.cpan.org via REST API. <b>dpt forward</b> will fall back to email (slower, won't mark patches and bugs forwarded) otherwise.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DPT_GITHUB_OAUTH</dt> 
<dd>In order to perform github operations, DPT_GITHUB_OAUTH must be set. See <b>dpt-github-oauth</b>(1) on how to obtain an access token for your github account, and <b>dpt-config</b>(5) on storing settings permanently in dpt.conf.</dd> 
<dt>DPT_GITHUB_ORGNAME</dt> 
<dd>Producing merge requests on github as a result of forwarding a patch requires that you belong to an organization that will own the cloned repositories from upstream. Therefore you'll need that some organization administrator invites you; for instance by using <b>dpt-invite-github</b>(1). <p>For more details about tuning merge requests through environment variables and their defaults, please see <b>Debian::PkgPerl::GitHub</b>(1).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Forwarding tutorial &lt;https://perl-team.pages.debian.net/forward.html&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2016 Alex Muntada.</dt> 
 
<dt>Copyright 2014 Salvatore Bonaccorso.</dt> 
 
<dt>Copyright 2014 Damyan Ivanov.</dt> 
 
<dt>Copyright 2011 Alessandro Ghedini.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
