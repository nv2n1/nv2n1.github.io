---
title: "devlink-lc(8)"
name: "devlink-lc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-lc/"
description: "devlink-lc – devlink line card configuration"
---

<p>devlink-lc – devlink line card configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] lc { COMMAND | help }</p><p>OPTIONS := { -V[ersion] }</p><p>devlink lc set DEV lc LC_INDEX [ type { LC_TYPE | notype } ]</p><p>devlink lc show [ DEV [ lc LC_INDEX ] ]</p><p>devlink lc help</p><h2>DESCRIPTION</h2> <h3>devlink lc set - change line card attributes</h3>
<dl> 
<dt><i>DEV</i></dt> 
<dd>Specifies the devlink device to operate on. <p> <br/> Format is: <br/> BUS_NAME/BUS_ADDRESS</p>  </dd> 
<dt><b>lc</b><i> LC_INDEX </i></dt> 
<dd>Specifies index of a line card slot to set.  </dd> 
<dt><b>type</b> { </dt> 
<dd><i>LC_TYPE</i> | <b>notype</b> } Type of line card to provision. Each driver provides a list of supported line card types which is shown in the output of <b>devlink lc show </b>command.  </dd>
</dl> <h3>devlink lc show - display line card attributes</h3>
<dl> 
<dt><i>DEV</i></dt> 
<dd>Specifies the devlink device to operate on. If this and <b>lc</b> arguments are omitted all line cards of all devices are listed.  </dd> 
<dt><b>lc</b><i> LC_INDEX </i></dt> 
<dd>Specifies index of a line card slot to show.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>devlink lc show</p>
<p>Shows the state of all line cards on the system.</p>
<p>devlink lc show pci/0000:01:00.0 lc 1</p>
<p>Shows the state of line card with index 1.</p>
<p>devlink lc set pci/0000:01:00.0 lc 1 type 16x100G</p>
<p>Sets type of specified line card to type <i>16x100G</i>.</p>
<p>devlink lc set pci/0000:01:00.0 lc 1 notype</p>
<p>Clears provisioning on a line card.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@nvidia.com&gt;</p>
