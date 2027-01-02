---
title: "fs_checkvolumes(1)"
name: "fs_checkvolumes"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_checkvolumes/"
description: "fs_checkvolumes – Forces the Cache Manager to update volume information"
---

<p>fs_checkvolumes – Forces the Cache Manager to update volume information</p> <h2>SYNOPSIS</h2>
<p>fs checkvolumes [-help]</p><p>fs checkv [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs checkvolumes</b> command discards the table of mappings between volume names and volume ID numbers that the Cache Manager stores in memory and uses when fetching data from volumes. The next time an application requests AFS data, the Cache Manager must contact the Volume Location (VL) Server for volume location information, and then an appropriate file server machine for the actual data.</p>
<p>The Cache Manager updates the table of mappings periodically (by default, hourly), but this command is useful if the issuer knows that a volume's name has changed, or that new read-only replicas of a volume have been released, because issuing it forces the Cache Manager to reference the changed volume.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The following message confirms that the command ran successfully.</p>

<pre>   All volumeID/name mappings checked.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
