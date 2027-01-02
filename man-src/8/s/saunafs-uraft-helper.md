---
title: "saunafs-uraft-helper(8)"
name: "saunafs-uraft-helper"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saunafs-uraft-helper/"
description: "saunafs-uraft-helper – SaunaFS HA suite helper"
---

<p>saunafs-uraft-helper – SaunaFS HA suite helper</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs-uraft-helper COMMAND [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p><b>saunafs-uraft-helper</b> is a helper script, used internally by <b>saunafs-uraft</b> to manage nodes.</p>
<p>The uRaft daemon performs leader election and then calls this helper to execute backend-specific <br/> actions (promote/demote, floating IP assignment, health checks). <br/> This split is intentional:</p>

<p>•<b>saunafs-uraft</b> implements the election logic.</p>

<p>•<b>saunafs-uraft-helper</b> implements the platform and SaunaFS-specific operations.</p>
<p>In production, it is important that helper commands are:</p>

<p>•Fast (bounded runtime, no unbounded retries).</p>

<p>•Deterministic and idempotent where possible.</p>

<p>•Strict about machine-readable output for commands used in voting.</p>
<p>Except for <b>isalive</b> and <b>metadata-version</b> (which can be useful for debugging), this script <br/> is intended to be called by <b>saunafs-uraft</b>.</p> <h2>COMMANDS</h2>
<p>The following commands are used by <b>saunafs-uraft</b>.</p>
<p><b>isalive</b></p>
<p>Checks whether the local metadata service is responsive.</p>
<p>This command must print exactly one of the following strings, without extra text:</p>

<p>•alive (exit status 0)</p>

<p>•dead (exit status non-zero)</p>
<p>The daemon uses this result to gate leader promotion (see blocked_promote in the uRaft status endpoint).</p>

<p><br/>
<b>Note</b></p><p>In the current implementation the helper wraps sfsmaster -o ha-cluster-managed isalive. <br/> If sfsmaster is wedged or slow to connect, <b>saunafs-uraft</b> may time out and log &quot;Isalive timeout&quot;.</p>
 <p><b>metadata-version</b> [<i>HOST</i> <i>PORT</i>]</p>
<p>Returns the local metadata version as an unsigned integer.</p>
<p>The daemon uses this to avoid electing a node with stale metadata. The command must print an integer (decimal) and nothing else.</p>
<p>If the metadata service is unhealthy, returning 0 is a safe choice because it prevents the node from being elected Leader.</p>
<p><b>promote</b></p>
<p>Promotes the local node to active master.</p>
<p>Typical responsibilities include:</p>

<p>•Switching sfsmaster personality to master.</p>

<p>•Ensuring metadata is consistent.</p>

<p>•Assigning the floating IP (VIP) to the configured interface.</p>
<p>On success the command should return exit status 0.</p>
<p><b>demote</b></p>
<p>Demotes the local node from active master to shadow.</p>
<p>Typical responsibilities include:</p>

<p>•Dropping the floating IP (VIP).</p>

<p>•Restarting sfsmaster with initial-personality=shadow.</p>
<p>This command is the cleanest way to ensure a former Leader re-joins as a shadow after failover.</p>
<p><b>dead</b></p>
<p>Handles the situation where the local metadata server is considered dead.</p>
<p>The default helper implementation drops the floating IP only. <br/> In some environments, you may also want to stop/restart sfsmaster or force a demotion to shadow; <br/> if you customize dead, keep it idempotent and fast.</p>
<p><b>assign-ip</b></p>
<p>Assigns the configured floating IP to the configured network interface.</p>
<p><b>drop-ip</b></p>
<p>Drops the configured floating IP from the configured network interface.</p>
<p><b>is-floating-ip-alive</b></p>
<p>Reports whether the floating IP is present on the local interface.</p>
<p>This is useful for debugging and for VIP watchdog behavior.</p>
<p>Other helper commands may exist (for example quick-stop and cleanup) and can be used <br/> by operators or by additional recovery logic.</p> <h2>FILES</h2>
<p>The helper script reads configuration from:</p>

<p>•@ETC_PATH@/saunafs-uraft.cfg</p>

<p>•@ETC_PATH@/sfsmaster.cfg</p>
<p>It may also read metadata state from:</p>

<p>•DATA_PATH configured in sfsmaster.cfg</p> <h2>EXIT STATUS</h2>
<p>The exact semantics depend on the command, but the general contract is:</p>

<p>•Exit status 0 indicates success.</p>

<p>•Non-zero exit status indicates failure.</p>
<p>For commands that are parsed by the daemon (isalive, metadata-version), stdout must remain machine-readable even on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the <br/> terms of the GNU General Public License as published by the Free Software <br/> Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY <br/> WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A <br/> PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with <br/> SaunaFS. If not, see <br/> <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs-uraft(8), saunafs-uraft.cfg(5)</p>
