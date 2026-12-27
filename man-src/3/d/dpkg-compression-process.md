---
title: "Dpkg::Compression::Process(3)"
name: "dpkg-compression-process"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-compression-process/"
description: "Dpkg::Compression::Process – run compression/decompression processes"
---

<p>Dpkg::Compression::Process – run compression/decompression processes</p> <h2>DESCRIPTION</h2>
<p>This module provides an object oriented interface to run and manage compression/decompression processes.</p> <h2>METHODS</h2>
<dl> 
<dt>$proc = Dpkg::Compression::Process-&gt;new(%opts)</dt> 
<dd>Create a new instance of the object. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>compression</b></dt> 
<dd>See $proc-&gt;<b>set_compression()</b>.</dd> 
<dt><b>compression_level</b></dt> 
<dd>See $proc-&gt;<b>set_compression_level()</b>.</dd>
</dl> 
<dl> 
<dt>$proc-&gt;set_compression($comp)</dt> 
<dd>Select the compression method to use. It errors out if the method is not supported according to <b>compression_is_supported()</b> (of Dpkg::Compression).</dd> 
<dt>$proc-&gt;set_compression_level($level)</dt> 
<dd>Select the compression level to use. It errors out if the level is not valid according to <b>compression_is_valid_level()</b> (of Dpkg::Compression).</dd> 
<dt>@exec = $proc-&gt;<b>get_compress_cmdline()</b></dt> 
 
<dt>@exec = $proc-&gt;<b>get_uncompress_cmdline()</b></dt> 
<dd>Returns a list ready to be passed to <b>exec()</b>, its first element is the program name (either for compression or decompression) and the following elements are parameters for the program. <p>When executed the program acts as a filter between its standard input and its standard output.</p> </dd> 
<dt>$proc-&gt;compress(%opts)</dt> 
<dd>Starts a compressor program. You must indicate where it will read its uncompressed data from and where it will write its compressed data to. This is accomplished by passing one parameter &quot;to_*&quot; and one parameter &quot;from_*&quot; as accepted by <b>Dpkg::IPC::spawn()</b>. <p>You must call <b>wait_end_process()</b> after having called this method to properly close the sub-process (and verify that it exited without error).</p> <p>Options:</p> <p>See <b>Dpkg::IPC::spawn()</b>.</p> </dd> 
<dt>$proc-&gt;uncompress(%opts)</dt> 
<dd>Starts a decompressor program. You must indicate where it will read its compressed data from and where it will write its uncompressed data to. This is accomplished by passing one parameter &quot;to_*&quot; and one parameter &quot;from_*&quot; as accepted by <b>Dpkg::IPC::spawn()</b>. <p>You must call <b>wait_end_process()</b> after having called this method to properly close the sub-process (and verify that it exited without error).</p> <p>Options:</p> <p>See <b>Dpkg::IPC::spawn()</b>.</p> </dd> 
<dt>$proc-&gt;wait_end_process(%opts)</dt> 
<dd>Call <b>Dpkg::IPC::wait_child()</b> to wait until the sub-process has exited and verify its return code. Any given option will be forwarded to the <b>wait_child()</b> function. Most notably you can use the &quot;no_check&quot; option to verify the return code yourself instead of letting <b>wait_child()</b> do it for you. <p>Options:</p> <p>See <b>Dpkg::IPC::wait_child()</b>.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
