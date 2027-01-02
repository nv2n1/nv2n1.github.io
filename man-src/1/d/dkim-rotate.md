---
title: "dkim-rotate(1)"
name: "dkim-rotate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dkim-rotate/"
description: "dkim-rotate – rotate and revoke and invalidate DKIM keys"
---

<p>dkim-rotate – rotate and revoke and invalidate DKIM keys</p> <h2>SYNOPSIS</h2>
<p>dkim-rotate [options] --new [instance ...]</p><p>dkim-rotate [options] --major [instance..]</p><p>dkim-rotate [options] --minor [instance ...]</p><p>dkim-rotate [options] --status [instance ...]</p><p>dkim-rotate [options] --reinstall [instance ...]</p><h2>DESCRIPTION</h2>
<p>dkim-rotate is a tool for managing DKIM (email antispam) keys in a manner that avoids unnecessarily making emails nonrepudiable.</p>
<p>For each instance, dkim-rotate maintains several keys concurrently, using “selectors” in a circular rotation.</p>
<p>See <b>dkim-rotate(7)</b> for the Principles of Operation, and details of how to configure your MTA, DNS, and WWW server.</p>
<p>If no <i>instance</i> is provided, dkim-rotate will operate on all instances matching [a-z][-_0-9a-z]* for which the configuration file /etc/dkim-rotate/<i>instance</i>.zone exists.</p>
<p>See <b>dkim-rotate(5)</b> for details about the instance configuration file.</p>
<p>If an <i>instance</i> is provided and contains a slash, it will be treated as a pathname; otherwise it will be taken as a reference to the configuration file in /etc.</p>
<p>dkim-rotate should normally be run out of cron. It will produce progress information on stdout. It will produce stderr output if and only if something is wrong.</p> <h2>MODE OPTIONS</h2>
<dl> 
<dt>--major</dt> 
<dd>Make progress. Create new keys, advance to using different keys, and reveal old keys, as necessary.</dd> 
<dt>--minor</dt> 
<dd>Make progress, but do not advance to using a new key. If you wish your keys to be rotated at particular times of the day or week, you should run with --major at those times, and --minor otherwise.</dd>
</dl> <p>For example, the suggested/default configuration runs with --major at 0400 local time. The effect is that emails sent on a particular day all cease to be repudiable at the same time.</p> <dl> 
<dt>--new</dt> 
<dd>Make progress, and, additionally, allow the creation of a new instance. Without --new, it is an error if there is a config file, but no recorded state.</dd> 
<dt>--reinstall</dt> 
<dd>Do not make any progress, but force recreation, reinstallation and reload of MTA and DNS output files.</dd> 
<dt>--status</dt> 
<dd>Produce a status report of all the relevant keys. Do not make any changes.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt>--etc-dir=<i>etc-dir</i></dt> 
<dd>Look for instance configuration files in <i>etc-dir</i> rather than /etc/dkim-rotate.</dd> 
<dt>--var-dir=<i>var-dir</i></dt> 
<dd>Look for instance state directories in <i>var-dir</i> rather than /var/lib/dkim-rotate.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2022 Ian Jackson and contributors to dkim-rotate.</p>
<p>There is NO WARRANTY.</p>
<p>SPDX-License-Identifier: GPL-3.0-or-later</p> <h2>SEE ALSO</h2>
<dl> 
<dt>dkim-rotate(5)</dt> 
<dd>Configuration file</dd> 
<dt>dkim-rotate(7)</dt> 
<dd>Principles of Operation</dd> 
<dt>RFC6376</dt> 
<dd>DKIM Signatures</dd>
</dl>
