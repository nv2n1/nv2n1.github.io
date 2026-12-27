---
title: "Dpkg::Source::Package(3)"
name: "dpkg-source-package"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-source-package/"
description: "Dpkg::Source::Package – manipulate Debian source packages"
---

<p>Dpkg::Source::Package – manipulate Debian source packages</p> <h2>DESCRIPTION</h2>
<p>This module provides a class that can manipulate Debian source packages. While it supports both the extraction and the creation of source packages, the only API that is officially supported is the one that supports the extraction of the source package.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$string = <b>get_default_diff_ignore_regex()</b></dt> 
<dd>Returns the default diff ignore regex.</dd> 
<dt>set_default_diff_ignore_regex($string)</dt> 
<dd>Set a regex as the new default diff ignore regex.</dd> 
<dt>@array = <b>get_default_tar_ignore_pattern()</b></dt> 
<dd>Returns the default tar ignore pattern, as an array.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$p = Dpkg::Source::Package-&gt;new(%opts, options =&gt; {})</dt> 
<dd>Creates a new object corresponding to a source package. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>When set to a <i>.dsc</i> file, it will be used to initialize the source package with its description.</dd> 
<dt><b>format</b></dt> 
<dd>If set to a valid value, and no filename has been specified, the object will be initialized for that format (since dpkg 1.19.3).</dd> 
<dt><b>options</b></dt> 
<dd>A hash ref which supports the following source package format options:</dd>
</dl> <dl> 
<dt><b>skip_debianization</b></dt> 
<dd>If set to 1, do not apply Debian changes on the extracted source package.</dd> 
<dt><b>skip_patches</b></dt> 
<dd>If set to 1, do not apply Debian-specific patches. This options is specific for source packages using format &quot;2.0&quot; and &quot;3.0 (quilt)&quot;.</dd> 
<dt><b>certs</b></dt> 
<dd>An array ref with a list of certificate keyrings to use for signature verification.</dd> 
<dt><b>use_vendor_certs</b></dt> 
<dd>If set to 0, the <b>check_signature()</b> method will not use vendor specific keyrings, only user supplied ones.</dd> 
<dt><b>require_valid_signature</b></dt> 
<dd>If set to 1, the <b>check_signature()</b> method will be stricter and will error out if the signature can't be verified.</dd> 
<dt><b>require_strong_checksums</b></dt> 
<dd>If set to 1, the <b>check_checksums()</b> method will be stricter and will error out if there is no strong checksum.</dd> 
<dt><b>copy_orig_tarballs</b></dt> 
<dd>If set to 1, the extraction will copy the upstream tarballs next the target directory. This is useful if you want to be able to rebuild the source package after its extraction.</dd>
</dl>  
<dl> 
<dt>$p-&gt;<b>get_filename()</b></dt> 
<dd>Returns the filename of the DSC file.</dd> 
<dt>$p-&gt;<b>get_files()</b></dt> 
<dd>Returns the list of files referenced by the source package. The filenames usually do not have any path information.</dd> 
<dt>$p-&gt;<b>check_checksums()</b></dt> 
<dd>Verify the checksums embedded in the DSC file. It requires the presence of the other files constituting the source package. If any inconsistency is discovered, it immediately errors out. It will make sure at least one strong checksum is present. <p>If the object has been created with the &quot;require_strong_checksums&quot; option, then any problem will result in a fatal error.</p> </dd> 
<dt>$p-&gt;<b>get_basedirname()</b></dt> 
<dd>Returns the default base directory name for the package.</dd> 
<dt>$p-&gt;get_upstream_signing_key($dir)</dt> 
<dd>Get the filename for the upstream key.</dd> 
<dt>$p-&gt;armor_original_tarball_signature($bin, $asc)</dt> 
<dd>Convert a signature from binary to ASCII armored form. If the signature file does not exist, it is a no-op. If the signature file is already ASCII armored then simply copy it, otherwise convert it from binary to ASCII armored form.</dd> 
<dt>$p-&gt;check_original_tarball_signature($dir, @asc)</dt> 
<dd>Verify the original upstream tarball signatures @asc using the upstream public keys. It requires the origin upstream tarballs, their signatures and the upstream signing key, as found in an unpacked source tree $dir. If any inconsistency is discovered, it immediately errors out.</dd> 
<dt>$bool = $p-&gt;<b>is_signed()</b></dt> 
<dd>Returns 1 if the DSC files contains an embedded OpenPGP signature. Otherwise returns 0.</dd> 
<dt>$p-&gt;<b>check_signature()</b></dt> 
<dd>Implement the same OpenPGP signature check that dpkg-source does. In case of problems, it prints a warning or errors out. <p>If the object has been created with the &quot;require_valid_signature&quot; option, then any problem will result in a fatal error.</p> </dd> 
<dt>$p-&gt;extract($targetdir)</dt> 
<dd>Extracts the source package in the target directory $targetdir. Beware that if $targetdir already exists, it will be erased (as long as the no_overwrite_dir option is set).</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.04 (dpkg 1.23.0)</h3>
<p>New options: certs, use_vendor_certs in $p-&gt;<b>check_checksums()</b>.</p> <h3>Version 2.03 (dpkg 1.22.7)</h3>
<p>New method: $p-&gt;<b>get_basedirname()</b>.</p> <h3>Version 2.02 (dpkg 1.21.10)</h3>
<p>New method: $p-&gt;<b>armor_original_tarball_signature()</b>.</p> <h3>Version 2.01 (dpkg 1.20.1)</h3>
<p>New method: $p-&gt;<b>get_upstream_signing_key()</b>.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>New method: $p-&gt;<b>check_original_tarball_signature()</b>.</p>
<p>Remove variable: $diff_ignore_default_regexp.</p>
<p>Hide variable: @tar_ignore_default_pattern.</p> <h3>Version 1.03 (dpkg 1.19.3)</h3>
<p>New option: format in <b>new()</b>.</p> <h3>Version 1.02 (dpkg 1.18.7)</h3>
<p>New option: require_strong_checksums in $p-&gt;<b>check_checksums()</b>.</p> <h3>Version 1.01 (dpkg 1.17.2)</h3>
<p>New functions: $p-&gt;<b>get_default_diff_ignore_regex()</b>, $p-&gt;<b>set_default_diff_ignore_regex()</b>, $p-&gt;<b>get_default_tar_ignore_pattern()</b>.</p>
<p>Deprecated variables: $diff_ignore_default_regexp, @tar_ignore_default_pattern</p> <h3>Version 1.00 (dpkg 1.16.1)</h3>
<p>Mark the module as public.</p>
