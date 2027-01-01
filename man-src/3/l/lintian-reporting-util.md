---
title: "Lintian::Reporting::Util(3)"
name: "lintian-reporting-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-reporting-util/"
description: "Lintian::Reporting::Util – Lintian utility functions"
---

<p>Lintian::Reporting::Util – Lintian utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Reporting::Util qw(load_state_cache find_backlog);
 my $cache = load_state_cache('path/to/state-dir');
 my @backlog = find_backlog('2.12', $cache);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a number of utility subs that are nice to have for the reporting framework, but on their own did not warrant their own module.</p>
<p>Most subs are imported only on request.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>load_state_cache(STATE_DIR)</dt> 
<dd>[Reporting tools only] Load the state cache from STATE_DIR.</dd> 
<dt>save_state_cache(STATE_DIR, STATE)</dt> 
<dd>[Reporting tools only] Save the STATE cache to STATE_DIR.</dd> 
<dt>find_backlog(LINTIAN_VERSION, STATE)</dt> 
<dd>[Reporting tools only] Given the current lintian version and the harness state, return a list of group ids that are part of the backlog. The list is sorted based on what version of Lintian processed the package. <p>Note the result is by design not deterministic to reduce the risk of all large packages being in the same run (e.g. like gcc-5 + gcc-5-cross + gcc-6 + gcc-6-cross).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
