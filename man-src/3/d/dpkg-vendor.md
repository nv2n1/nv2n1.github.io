---
title: "Dpkg::Vendor(3)"
name: "dpkg-vendor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-vendor/"
description: "Dpkg::Vendor – get access to some vendor specific information"
---

<p>Dpkg::Vendor – get access to some vendor specific information</p> <h2>DESCRIPTION</h2>
<p>The files in $Dpkg::CONFDIR/origins/ can provide information about various vendors who are providing Debian packages. Currently those files look like this:</p>

<pre>  Vendor: Debian
  Vendor-URL: https://www.debian.org/
  Bugs: debbugs://bugs.debian.org
</pre>
<p>If the vendor derives from another vendor, the file should document the relationship by listing the base distribution in the Parent field:</p>

<pre>  Parent: Debian
</pre>
<p>The file should be named according to the vendor name. The usual convention is to name the vendor file using the vendor name in all lowercase, but some variation is permitted. Namely, spaces are mapped to dashes ('-'), and the file can have the same casing as the Vendor field, or it can be capitalized.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$dir = <b>get_vendor_dir()</b></dt> 
<dd>Returns the current dpkg origins directory name, where the vendor files are stored.</dd> 
<dt>$fields = get_vendor_info([$name])</dt> 
<dd>Returns a Dpkg::Control object with the information parsed from the corresponding vendor file in $Dpkg::CONFDIR/origins/. If $name is omitted, it will use $Dpkg::CONFDIR/origins/default which is supposed to be a symlink to the vendor of the currently installed operating system. Returns undef if there's no file for the given vendor.</dd> 
<dt>$name = get_vendor_file([$name])</dt> 
<dd>Check if there's a file for the given vendor and returns its name. <p>The vendor filename will be derived from the vendor name, by replacing any number of non-alphanumeric characters (that is <b>[^A-Za-z0-9]</b>) into &quot;<b>-</b>&quot;, then the resulting name will be tried in sequence by lower-casing it, keeping it as is, lower-casing then capitalizing it, and capitalizing it.</p> </dd> 
<dt>$name = <b>get_current_vendor()</b></dt> 
<dd>Returns the name of the current vendor. If DEB_VENDOR is set, it uses that first, otherwise it falls back to parsing $Dpkg::CONFDIR/origins/default. If that file doesn't exist, it returns undef.</dd> 
<dt>$object = get_vendor_object($name)</dt> 
<dd>Return the Dpkg::Vendor::* object of the corresponding vendor. If $name is omitted, return the object of the current vendor. If no vendor can be identified, then return the Dpkg::Vendor::Default object. <p>The module name will be derived from the vendor name, by splitting parts around groups of non alphanumeric character (that is <b>[^A-Za-z0-9]</b>) separators, by either capitalizing or lower-casing and capitalizing each part and then joining them without the separators. So the expected casing is based on the one from the <b>Vendor</b> field in the <i>origins</i> file.</p> </dd> 
<dt>run_vendor_hook($hookid, @params)</dt> 
<dd>Run a hook implemented by the current vendor object.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.03 (dpkg 1.22.12)</h3>
<p>Obsolete behavior: <b>get_vendor_file()</b> and <b>get_vendor_object()</b> no longer support the deprecated behavior from 1.02.</p> <h3>Version 1.02 (dpkg 1.21.10)</h3>
<p>Deprecated behavior: <b>get_vendor_file()</b> loading vendor files with no special characters remapping. <b>get_vendor_object()</b> loading vendor module names with no special character stripping.</p> <h3>Version 1.01 (dpkg 1.17.0)</h3>
<p>New function: <b>get_vendor_dir()</b>.</p> <h3>Version 1.00 (dpkg 1.16.1)</h3>
<p>Mark the module as public.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-origin/">deb-origin</a></b>(5).</p>
