---
title: "mmtarfilter(1)"
name: "mmtarfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmtarfilter/"
description: "mmtarfilter – filter a tarball like dpkg does"
---

<p>mmtarfilter – filter a tarball like dpkg does</p> <h2>DESCRIPTION</h2>
<p>usage: mmtarfilter [-h] [--path-exclude pattern] [--path-include pattern]</p>
<dl> 
 
<dd>[--pax-exclude pattern] [--pax-include pattern] [--type-exclude type] [--transform EXPRESSION] [--strip-components NUMBER] [--idshift NUM]</dd>
</dl>
<p>Filters a tarball on standard input by the same rules as the dpkg <b>--path-exclude</b> and <b>--path-include</b> options and writes resulting tarball to standard output. See <a href="/docs/linux/man/1-dpkg/">dpkg</a>(1) for information on how these two options work in detail. To reuse the exact same semantics as used by dpkg, paths must be given as <i>/path</i> and not as ./path even though they might be stored as such in the tarball.</p>
<p>Secondly, filter out unwanted pax extended headers using <b>--pax-exclude</b> and <b>--pax-include</b>. This is useful in cases where a tool only accepts certain xattr prefixes. For example tar2sqfs only supports SCHILY.xattr.user.*, SCHILY.xattr.trusted.* and SCHILY.xattr.security.* but not SCHILY.xattr.system.posix_acl_default.*.</p>
<p>Both types of options use Unix shell-style wildcards:</p>
<dl> 
 
<dd>* matches everything ? matches any single character</dd> 
 
<dd>[seq] matches any character in seq</dd> 
 
<dd>[!seq] matches any character not in seq</dd>
</dl>
<p>Thirdly, filter out files matching a specific tar archive member type using <b>--type-exclude</b>. Valid type names are REGTYPE (regular file), LNKTYPE (hardlink), SYMTYPE (symlink), CHRTYPE (character special), BLKTYPE (block special), DIRTYPE (directory), FIFOTYPE (fifo) or their tar format flag value (0-6, respectively).</p>
<p>Fourthly, transform the path of tar members using a sed expression just as with GNU tar <b>--transform</b>.</p>
<p>Fifthly, strip leading directory components off of tar members. Just as with GNU tar <b>--strip-components</b>, tar members that have less or equal components in their path are not passed through.</p>
<p>Lastly, shift user id and group id of each entry by the value given by the <b>--idshift</b> argument. The resulting uid or gid must not be negative.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--path-exclude</b> pattern</dt> 
<dd>Exclude path matching the given shell pattern. This option can be specified multiple times.</dd> 
<dt><b>--path-include</b> pattern</dt> 
<dd>Re-include a pattern after a previous exclusion. This option can be specified multiple times.</dd> 
<dt><b>--pax-exclude</b> pattern</dt> 
<dd>Exclude pax header matching the given globbing pattern. This option can be specified multiple times.</dd> 
<dt><b>--pax-include</b> pattern</dt> 
<dd>Re-include a pax header after a previous exclusion. This option can be specified multiple times.</dd> 
<dt><b>--type-exclude</b> type</dt> 
<dd>Exclude certain member types by their type. Choose types either by their name (REGTYPE, LNKTYPE, SYMTYPE, CHRTYPE, BLKTYPE, DIRTYPE, FIFOTYPE) or by their tar format flag values (0-6, respectively). This option can be specified multiple times.</dd> 
<dt><b>--transform</b>, <b>--xform</b> EXPRESSION</dt> 
<dd>Use sed replace EXPRESSION to transform file names. This option can be specified multiple times.</dd> 
<dt><b>--strip-components</b> NUMBER</dt> 
<dd>Strip NUMBER leading components from file names</dd> 
<dt><b>--idshift</b> NUM</dt> 
<dd>Integer value by which to shift the uid and gid of each entry</dd>
</dl>
