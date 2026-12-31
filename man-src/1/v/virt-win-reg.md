---

title: "virt-win-reg(1)"
name: "virt-win-reg"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-win-reg/"
description: "virt-win-reg – Export and merge Windows Registry entries from a Windows guest"
---

<p>virt-win-reg – Export and merge Windows Registry entries from a Windows guest</p> <h2>SYNOPSIS</h2>
<pre><code> virt-win-reg domname 'HKLM\Path\To\Subkey'
 virt-win-reg domname 'HKLM\Path\To\Subkey' name
 virt-win-reg domname 'HKLM\Path\To\Subkey' @
 virt-win-reg --merge domname [input.reg ...]
 virt-win-reg [--options] disk.img ... # instead of domname</code></pre><h2>WARNING</h2>
<p>You must <i>not</i> use &quot;virt-win-reg&quot; with the <i>--merge</i> option on live virtual machines. If you do this, you <i>will</i> get irreversible disk corruption in the VM. &quot;virt-win-reg&quot; tries to stop you from doing this, but doesn't catch all cases.</p>
<p>Modifying the Windows Registry is an inherently risky operation. The format is deliberately obscure and undocumented, and Registry changes can leave the system unbootable. Therefore when using the <i>--merge</i> option, make sure you have a reliable backup first.</p> <h2>DESCRIPTION</h2>
<p>This program can export and merge Windows Registry entries from a Windows guest.</p>
<p>The first parameter is the libvirt guest name or the raw disk image of a Windows guest.</p>
<p>If <i>--merge</i> is <i>not</i> specified, then the chosen registry key is displayed/exported (recursively). For example:</p>

<pre> $ virt-win-reg Windows7 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft'
</pre>
<p>You can also display single values from within registry keys, for example:</p>

<pre> $ cvkey='HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
 $ virt-win-reg Windows7 $cvkey ProductName
 Windows 7 Enterprise
</pre>
<p>With <i>--merge</i>, you can merge a textual regedit file into the Windows Registry:</p>

<pre> $ virt-win-reg --merge Windows7 changes.reg
</pre> <h3>NOTE</h3>
<p>This program is only meant for simple access to the registry. If you want to do complicated things with the registry, we suggest you download the Registry hive files from the guest using <b>libguestfs</b>(3) or <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) and access them locally, eg. using <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1) or <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging messages.</dd> 
<dt><b>-c URI</b></dt> 
 
<dt><b>--connect URI</b></dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly, then libvirt is not used at all.</p> </dd> 
<dt><b>--format</b> raw</dt> 
<dd>Specify the format of disk images given on the command line. If this is omitted then the format is autodetected from the content of the disk image. <p>If disk images are requested from libvirt, then this program asks libvirt for this information. In this case, the value of the format parameter is ignored.</p> <p>If working with untrusted raw-format guest disk images, you should ensure the format is always specified.</p> </dd> 
<dt><b>--merge</b></dt> 
<dd>In merge mode, this merges a textual regedit file into the Windows Registry of the virtual machine. If this flag is <i>not</i> given then virt-win-reg displays or exports Registry entries instead. <p>Note that <i>--merge</i> is <i>unsafe</i> to use on live virtual machines, and will result in disk corruption. However exporting (without this flag) is always safe.</p> </dd> 
<dt><b>--encoding</b> UTF-16LE|ASCII</dt> 
<dd>When merging (only), you may need to specify the encoding for strings to be used in the hive file. This is explained in detail in &quot;ENCODING STRINGS&quot; in <b>Win::Hivex::Regedit</b>(3). <p>The default is to use UTF-16LE, which should work with recent versions of Windows.</p> </dd> 
<dt><b>--unsafe-printable-strings</b></dt> 
<dd>When exporting (only), assume strings are UTF-16LE and print them as strings instead of hex sequences. Remove the final zero codepoint from strings if present. <p>This is unsafe and does not preserve the fidelity of strings in the original Registry for various reasons:</p> </dd>
</dl> <ul> <li>Assumes the original encoding is UTF-16LE. ASCII strings and strings in other encodings will be corrupted by this transformation.</li> <li>Assumes that everything which has type 1 or 2 is really a string and that everything else is not a string, but the type field in real Registries is not reliable.</li> <li>Loses information about whether a zero codepoint followed the string in the Registry or not.</li>
</ul> <p>This all happens because the Registry itself contains no information about how strings are encoded (see &quot;ENCODING STRINGS&quot; in <b>Win::Hivex::Regedit</b>(3)).</p>
<p>You should only use this option for quick hacking and debugging of the Registry contents, and <i>never</i> use it if the output is going to be passed into another program or stored in another Registry.</p> <h2>SUPPORTED SYSTEMS</h2>
<p>The program currently supports Windows NT-derived guests starting with Windows XP through to at least Windows 8.</p>
<p>The following Registry keys are supported:</p>
<dl> 
<dt>&quot;HKEY_LOCAL_MACHINE\SAM&quot;</dt> 
 
<dt>&quot;HKEY_LOCAL_MACHINE\SECURITY&quot;</dt> 
 
<dt>&quot;HKEY_LOCAL_MACHINE\SOFTWARE&quot;</dt> 
 
<dt>&quot;HKEY_LOCAL_MACHINE\SYSTEM&quot;</dt> 
 
<dt>&quot;HKEY_USERS\.DEFAULT&quot;</dt> 
 
<dt>&quot;HKEY_USERS\<i>SID</i>&quot;</dt> 
<dd>where <i>SID</i> is a Windows User SID (eg. &quot;S-1-5-18&quot;).</dd> 
<dt>&quot;HKEY_USERS\<i>username</i>&quot;</dt> 
<dd>where <i>username</i> is a local user name (this is a libguestfs extension).</dd>
</dl>
<p>You can use &quot;HKLM&quot; as a shorthand for &quot;HKEY_LOCAL_MACHINE&quot;, and &quot;HKU&quot; for &quot;HKEY_USERS&quot;.</p>
<p>The literal keys &quot;HKEY_USERS\$SID&quot; and &quot;HKEY_CURRENT_USER&quot; are not supported (there is no &quot;current user&quot;).</p> <h3>WINDOWS 8</h3>
<p>Windows 8 &quot;fast startup&quot; can prevent virt-win-reg from being able to edit the Registry. See &quot;WINDOWS HIBERNATION AND WINDOWS 8 FAST STARTUP&quot; in <b>guestfs</b>(3).</p> <h2>ENCODING</h2>
<p>&quot;virt-win-reg&quot; expects that regedit files have already been re-encoded in the local encoding. Usually on Linux hosts, this means UTF-8 with Unix-style line endings. Since Windows regedit files are often in UTF-16LE with Windows-style line endings, you may need to re-encode the whole file before or after processing.</p>
<p>To re-encode a file from Windows format to Linux (before processing it with the <i>--merge</i> option), you would do something like this:</p>

<pre> iconv -f utf-16le -t utf-8 &lt; win.reg | dos2unix &gt; linux.reg
</pre>
<p>To go in the opposite direction, after exporting and before sending the file to a Windows user, do something like this:</p>

<pre> unix2dos linux.reg | iconv -f utf-8 -t utf-16le &gt; win.reg
</pre>
<p>For more information about encoding, see <b>Win::Hivex::Regedit</b>(3).</p>
<p>If you are unsure about the current encoding, use the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command. Recent versions of Windows regedit.exe produce a UTF-16LE file with Windows-style (CRLF) line endings, like this:</p>

<pre> $ file software.reg
 software.reg: Little-endian UTF-16 Unicode text, with very long lines,
 with CRLF line terminators
</pre>
<p>This file would need conversion before you could <i>--merge</i> it.</p> <h2>CurrentControlSet etc.</h2>
<p>Registry keys like &quot;CurrentControlSet&quot; don’t really exist in the Windows Registry at the level of the hive file, and therefore you cannot modify these.</p>
<p>&quot;CurrentControlSet&quot; is usually an alias for &quot;ControlSet001&quot;. In some circumstances it might refer to another control set. The way to find out is to look at the &quot;HKLM\SYSTEM\Select&quot; key:</p>

<pre> # virt-win-reg WindowsGuest 'HKLM\SYSTEM\Select'
 [HKEY_LOCAL_MACHINE\SYSTEM\Select]
 &quot;Current&quot;=dword:00000001
 &quot;Default&quot;=dword:00000001
 &quot;Failed&quot;=dword:00000000
 &quot;LastKnownGood&quot;=dword:00000002
</pre>
<p>&quot;Current&quot; is the one which Windows will choose when it boots.</p>
<p>Similarly, other &quot;Current...&quot; keys in the path may need to be replaced.</p> <h2>DELETING REGISTRY KEYS AND VALUES</h2>
<p>To delete a whole registry key, use the syntax:</p>

<pre> [-HKEY_LOCAL_MACHINE\Foo]
</pre>
<p>To delete a single value within a key, use the syntax:</p>

<pre> [HKEY_LOCAL_MACHINE\Foo]
 &quot;Value&quot;=-
</pre> <h2>WINDOWS TIPS</h2>
<p>Note that some of these tips modify the guest disk image. The guest <i>must</i> be shut off, else you will get disk corruption.</p> <h3>RUNNING A BATCH SCRIPT WHEN A USER LOGS IN</h3>
<p>Prepare a DOS batch script, VBScript or executable. Upload this using <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1). For this example the script is called &quot;test.bat&quot; and it is uploaded into &quot;C:\&quot;:</p>

<pre> guestfish -i -d WindowsGuest upload test.bat /test.bat
</pre>
<p>Prepare a regedit file containing the registry change:</p>

<pre> cat &gt; test.reg &lt;&lt;'EOF'
 [HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce]
 &quot;Test&quot;=&quot;c:\\test.bat&quot;
 EOF
</pre>
<p>In this example we use the key &quot;RunOnce&quot; which means that the script will run precisely once when the first user logs in. If you want it to run every time a user logs in, replace &quot;RunOnce&quot; with &quot;Run&quot;.</p>
<p>Now update the registry:</p>

<pre> virt-win-reg --merge WindowsGuest test.reg
</pre> <h3>INSTALLING A SERVICE</h3>
<p>This section assumes you are familiar with Windows services, and you either have a program which handles the Windows Service Control Protocol directly or you want to run any program using a service wrapper like SrvAny or the free RHSrvAny.</p>
<p>First upload the program and optionally the service wrapper. In this case the test program is called &quot;test.exe&quot; and we are using the RHSrvAny wrapper:</p>

<pre> guestfish -i -d WindowsGuest &lt;&lt;EOF
   upload rhsrvany.exe /rhsrvany.exe
   upload test.exe /test.exe
 EOF
</pre>
<p>Prepare a regedit file containing the registry changes. In this example, the first registry change is needed for the service itself or the service wrapper (if used). The second registry change is only needed because I am using the RHSrvAny service wrapper.</p>

<pre> cat &gt; service.reg &lt;&lt;'EOF'
 [HKLM\SYSTEM\ControlSet001\services\RHSrvAny]
 &quot;Type&quot;=dword:00000010
 &quot;Start&quot;=dword:00000002
 &quot;ErrorControl&quot;=dword:00000001
 &quot;ImagePath&quot;=&quot;c:\\rhsrvany.exe&quot;
 &quot;DisplayName&quot;=&quot;RHSrvAny&quot;
 &quot;ObjectName&quot;=&quot;NetworkService&quot;
 
 [HKLM\SYSTEM\ControlSet001\services\RHSrvAny\Parameters]
 &quot;CommandLine&quot;=&quot;c:\\test.exe&quot;
 &quot;PWD&quot;=&quot;c:\\Temp&quot;
 EOF
</pre>
<p>Notes:</p>
<ul> <li>For use of &quot;ControlSet001&quot; see the section above in this manual page. You may need to adjust this according to the control set that is in use by the guest.</li> <li>&quot;ObjectName&quot; controls the privileges that the service will have. An alternative is &quot;ObjectName&quot;=&quot;LocalSystem&quot; which would be the most privileged account.</li> <li>For the meaning of the magic numbers, see this Microsoft KB article: http://support.microsoft.com/kb/103000.</li>
</ul>
<p>Update the registry:</p>

<pre> virt-win-reg --merge WindowsGuest service.reg
</pre> <h2>SHELL QUOTING</h2>
<p>Be careful when passing parameters containing &quot;\&quot; (backslash) in the shell. Usually you will have to use 'single quotes' or double backslashes (but not both) to protect them from the shell.</p>
<p>Paths and value names are case-insensitive.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b>virt-tail</b>(1), <b>Sys::Guestfs</b>(3), <b>Win::Hivex</b>(3), <b>Win::Hivex::Regedit</b>(3), <b>Sys::Virt</b>(3), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
