---
title: "nfsconf(8)"
name: "nfsconf"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsconf/"
description: "nfsconf – Query various NFS configuration settings"
---

<p>nfsconf – Query various NFS configuration settings</p> <h2>SYNOPSIS</h2>
<p>nfsconf --dump [-v|--verbose] [-f|--file infile.conf] [outfile]</p><p>nfsconf --entry [--arg subsection] section tag</p><p>nfsconf --get [-v|--verbose] [-f|--file infile.conf] [-a|--arg subsection] section tag</p><p>nfsconf --isset [-v|--verbose] [-f|--file infile.conf] [-a|--arg subsection] section tag</p><p>nfsconf --set [-v|--verbose] [-m|--modified Modified by text] [-f|--file infile.conf] [-a|--arg subsection] section tag value</p><p>nfsconf --unset [-v|--verbose] [-f|--file infile.conf] [-a|--arg subsection] section tag</p><h2>DESCRIPTION</h2>
<p>The <b>nfsconf</b> command can be used to test for and retrieve configuration settings from a range of nfs-utils configuration files.</p> <h3>Modes</h3>
<p>The following modes are available:</p>
<dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Output an alphabetically sorted dump of the current configuration in conf file format. Accepts an optional filename in which to write the output.</dd> 
<dt><b>-e, --entry</b></dt> 
<dd>retrieve the config entry rather than its current expanded value</dd> 
<dt><b>-i, --isset</b></dt> 
<dd>Test if a specific tag has a value set.</dd> 
<dt><b>-g, --get</b></dt> 
<dd>Output the current value of the specified tag.</dd> 
<dt><b>-s, --set</b></dt> 
<dd>Update or Add a tag and value to the config file in a specified section, creating the tag, section, and file if necessary. If the section is defined as '#' then a comment is appended to the file. If a comment is set with a tag name then any exiting tagged comment with a matching name is replaced.</dd> 
<dt><b>-u, --unset</b></dt> 
<dd>Remove the specified tag and its value from the config file.</dd>
</dl> <h2>OPTIONS</h2> <h3>Options valid in all modes</h3>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity and print debugging information.</dd> 
<dt><b>-f, --file <i>infile</i></b></dt> 
<dd>Select a different config file to operate upon, default is <i>/etc/nfs.conf</i></dd>
</dl> <h3>Options only valid in <b>--entry</b> and <b>--get</b> and <b>--isset</b> modes.</h3>
<dl> 
<dt><b>-a, --arg <i>subsection</i></b></dt> 
<dd>Select a specific sub-section</dd>
</dl> <h3>Options only valid in <b>--set</b> mode.</h3>
<p><b>-m, --modified <i>&quot;Modified by nfsconf&quot;</i></b> Set the text on the Modified date comment in the file. Set to empty to remove.</p> <h2>EXIT STATUS</h2> <h3><b>--isset</b> mode</h3>
<p>In this mode the command will return success (0) if the selected tag has a value, any other exit code indicates the value is not set, or some other error has occurred.</p> <h3>all other modes</h3>
<p>Success is indicated by an exit status of zero, any other status indicates an error. Error messages are output on stderr, and increasing verbosity will give more detailed explanations if any are available.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>nfsconf -v --dump --file /tmp/testconf.conf sorted.conf</b></dt> 
<dd>Check a new config file for syntax errors and output a sorted version for ease of comparison with existing settings.</dd> 
<dt><b>if ! nfsconf --isset gssd preferred-realm ; then echo 'No preferred realm configured for gss'; fi</b></dt> 
<dd>The tool allows for easy testing of configuration values from shell scripts, here we test if a specific value has been set.</dd> 
<dt><b>nfsconf --file /etc/nfsmount.conf --get --arg /home MountPoint background</b></dt> 
<dd>Show default value for <i>background</i> option for NFS mounts of the <i>/home</i> path.</dd> 
<dt><b>nfsconf --file /etc/nfs.conf --set nfsd debug 1</b></dt> 
<dd>Enable debugging in nfsd</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/nfs.conf</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nfsd/">nfsd</a></b>(8), <b><a href="/docs/linux/man/8-exportfs/">exportfs</a></b>(8), <b><a href="/docs/linux/man/8-idmapd/">idmapd</a></b>(8), <b><a href="/docs/linux/man/8-statd/">statd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Justin Mitchell &lt;jumitche@redhat.com&gt;</p>
