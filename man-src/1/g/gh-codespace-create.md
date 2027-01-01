---
title: "gh-codespace-create(1)"
name: "gh-codespace-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-create/"
description: "gh-codespace-create – Create a codespace"
---

<p>gh-codespace-create – Create a codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace create [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>repository branch  </dd> 
<dt><b>--default-permissions</b></dt> 
<dd>do not prompt to accept additional permissions requested by the codespace  </dd> 
<dt><b>--devcontainer-path</b> <b>&lt;string&gt;</b></dt> 
<dd>path to the devcontainer.json file to use when creating codespace  </dd> 
<dt><b>-d</b>, <b>--display-name</b> <b>&lt;string&gt;</b></dt> 
<dd>display name for the codespace (48 characters or less)  </dd> 
<dt><b>--idle-timeout</b> <b>&lt;duration&gt;</b></dt> 
<dd>allowed inactivity before codespace is stopped, e.g. &quot;10m&quot;, &quot;1h&quot;  </dd> 
<dt><b>-l</b>, <b>--location</b> <b>&lt;string&gt;</b></dt> 
<dd>location: {EastUs|SouthEastAsia|WestEurope|WestUs2} (determined automatically if not provided)  </dd> 
<dt><b>-m</b>, <b>--machine</b> <b>&lt;string&gt;</b></dt> 
<dd>hardware specifications for the VM  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>repository name with owner: user/repo  </dd> 
<dt><b>--retention-period</b> <b>&lt;duration&gt;</b></dt> 
<dd>allowed time after shutting down before the codespace is automatically deleted (maximum 30 days), e.g. &quot;1h&quot;, &quot;72h&quot;  </dd> 
<dt><b>-s</b>, <b>--status</b></dt> 
<dd>show status of post-create command and dotfiles  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>create codespace from browser, cannot be used with --display-name, --idle-timeout, or --retention-period   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
