---
title: "dnf5.conf-vendorpolicy(5)"
name: "dnf5-conf-vendorpolicy"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf-vendorpolicy/"
description: "dnf5.conf-vendorpolicy – DNF5 Vendor Change Policy File Reference"
---

<p>dnf5.conf-vendorpolicy – DNF5 Vendor Change Policy File Reference</p> <h2>DESCRIPTION</h2>
<p>The vendor change policy configuration files define rules for allowed package vendor changes. They specify which vendors (outgoing) are allowed to change to which other vendors (incoming). Vendor matching is performed during package replacement (upgrade/downgrade/reinstall) operations when the allow_vendor_change option is disabled.</p>
<p>The configuration files use <b>TOML format</b>.</p> <h2>SUPPORTED VERSIONS</h2>
<p>The vendor change policy configuration format supports two versions:</p> <ul> <li><b>Version 1.1</b> - Enhanced version with flexible vendor mapping and package filtering. See DNF5 Vendor Change Policy File Reference - v1.1</li> <li><b>Version 1.0</b> - Basic vendor mapping with strict rules. See DNF5 Vendor Change Policy File Reference - v1.0</li>
</ul><p>Each configuration file must specify its version using the <b>version</b> field.</p>
<p><b>Note:</b></p> <p>Version 1.1 is the recommended format and is fully backward compatible with version 1.0. All valid 1.0 configurations work with 1.1 by simply changing the version field. Version 1.0 is maintained only for compatibility with existing configurations.</p><p>For detailed information about each version's syntax and features, please refer to the version-specific documentation:</p> <ul> <li>DNF5 Vendor Change Policy File Reference - v1.1</li> <li>DNF5 Vendor Change Policy File Reference - v1.0</li>
</ul><h2>CONFIGURATION FILE LOCATIONS</h2>
<p>Vendor change policy files are read from the following directories:</p> <dl> 
<dt><b><b>/etc/dnf/vendors.d/</b></b></dt> 
<dd>System configuration directory</dd> 
<dt><b><b>/usr/share/dnf5/vendors.d/</b></b></dt> 
<dd>Distribution configuration directory</dd>
</dl><p>Only files with the <b>.conf</b> extension are considered. Configuration files are sorted alphanumerically by their filename and then read in this sorted order.</p>
<p>If a file with the same name exists in both directories, the file from <b>/etc/dnf/vendors.d/</b> is used. This implies that the distribution configuration file can be simply overridden by creating a file with the same name in the <b>/etc/dnf/vendors.d/</b> directory.</p> <h2>SEE ALSO</h2> <ul> <li><b>dnf5.conf-vendorpolicy-v1_1(5)</b>, DNF5 Vendor Change Policy File Reference - v1.1</li> <li><b>dnf5.conf-vendorpolicy-v1_0(5)</b>, DNF5 Vendor Change Policy File Reference - v1.0</li> <li><b>dnf5.conf(5)</b>, DNF5 Configuration Reference</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
