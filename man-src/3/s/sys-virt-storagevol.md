---
title: "Sys::Virt::StorageVol(3)"
name: "sys-virt-storagevol"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-storagevol/"
description: "Sys::Virt::StorageVol – Represent & manage a libvirt storage volume"
---

<p>Sys::Virt::StorageVol – Represent &amp; manage a libvirt storage volume</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::StorageVol&quot; module represents a storage volume managed by libvirt. A storage volume is always associated with a containing storage pool (&quot;Sys::Virt::StoragePool&quot;).</p> <h2>METHODS</h2>
<dl> 
<dt>my $name = $vol-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the storage vol</dd> 
<dt>my $name = $vol-&gt;<b>get_key()</b></dt> 
<dd>Returns a string with a globally unique key for the storage vol</dd> 
<dt>my $name = $vol-&gt;<b>get_path()</b></dt> 
<dd>Returns a string with a locally unique file path of the storage vol</dd> 
<dt>my $xml = $vol-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the storage vol's configuration</dd> 
<dt>$vol-&gt;delete($flags)</dt> 
<dd>Immediately delete the storage volume freeing its storage resources. The &quot;flags&quot; parameter indicates any special action to be taken when deleting the volume.</dd> 
<dt>$vol-&gt;resize($newcapacity, $flags=0)</dt> 
<dd>Adjust the size of the storage volume. The $newcapacity value semantics depend on the $flags parameter. If $flags specifies &quot;RESIZE_DELTA&quot; then the $newcapacity is relative to the current size. If $flags specifies &quot;RESIZE_SHRINK&quot; then the $newcapacity value is the amount of space to remove</dd> 
<dt>$vol-&gt;wipe($flags = 0)</dt> 
<dd>Clear the data in the storage volume to avoid future information leak. The &quot;flags&quot; parameter is currently unused and defaults to zero.</dd> 
<dt>$vol-&gt;wipe_pattern($algorithm, $flags = 0)</dt> 
<dd>Clear the data in the storage volume to avoid future information leak. The $algorithm parameter specifies the data pattern used to erase data, and should be one of the WIPE ALGORITHM CONSTANTS listed later. The &quot;flags&quot; parameter is currently unused and defaults to zero.</dd> 
<dt>my $info = $vol-&gt;get_info($flags = 0)</dt> 
<dd>Retrieve live information about the storage volume. The returned $info hash reference contains three keys. &quot;type&quot; indicates whether the volume is a file or block device. &quot;capacity&quot; provides the maximum logical size of the volume. &quot;allocation&quot; provides the current physical usage of the volume. The allocation may be less than the capacity for sparse, or grow-on-demand volumes. The allocation may also be larger than the capacity, if there is a metadata overhead for the volume format. $flags may take one of the values</dd>
</dl> <dl> 
<dt>Sys::Virt::StorageVol::USE_ALLOCATION</dt> 
<dd>Return the current allocation in allocation</dd> 
<dt>Sys::Virt::StorageVol::GET_PHYSICAL</dt> 
<dd>Return the physical size in allocation</dd>
</dl> 
<dl> 
<dt>$vol-&gt;download($st, $offset, $length, $flags=0);</dt> 
<dd>Download data from $vol using the stream $st. If $offset and $length are non-zero, then restrict data to the specified volume byte range. The $flags accept the following values:</dd>
</dl> <dl> 
<dt>Sys::Virt::StorageVol::VOL_DOWNLOAD_SPARSE_STREAM</dt> 
<dd>If this flag is is set in @flags effective transmission of holes is enabled. This assumes using the stream $st with combination of &quot;sparse_recv_all&quot; or &quot;recv($flags = VIR_STREAM_RECV_STOP_AT_HOLE)&quot; for honouring holes sent by server.</dd>
</dl> 
<dl> 
<dt>$vol-&gt;upload($st, $offset, $length, $flags=0);</dt> 
<dd>Upload data to $vol using the stream $st. If $offset and $length are non-zero, then restrict data to the specified volume byte range. The $flags accept the following values:</dd>
</dl> <dl> 
<dt>Sys::Virt::StorageVol::VOL_UPLOAD_SPARSE_STREAM</dt> 
<dd>If this is set in $flags effective transmission of holes is enabled. This assumes using the stream $st with combination of &quot;sparse_send_all&quot; or &quot;send_hole&quot; to preserve source file sparseness.</dd>
</dl>  <h2>CONSTANTS</h2>
<p>The following sets of constants are useful when dealing with storage volumes</p> <h3>VOLUME TYPES</h3>
<p>The following constants are useful for interpreting the &quot;type&quot; field in the hash returned by the &quot;get_info&quot; method</p>
<dl> 
<dt>Sys::Virt::StorageVol::TYPE_FILE</dt> 
<dd>The volume is a plain file</dd> 
<dt>Sys::Virt::StorageVol::TYPE_BLOCK</dt> 
<dd>The volume is a block device</dd> 
<dt>Sys::Virt::StorageVol::TYPE_DIR</dt> 
<dd>The volume is a directory</dd> 
<dt>Sys::Virt::StorageVol::TYPE_NETWORK</dt> 
<dd>The volume is a network source</dd> 
<dt>Sys::Virt::StorageVol::TYPE_NETDIR</dt> 
<dd>The volume is a network directory</dd> 
<dt>Sys::Virt::StorageVol::TYPE_PLOOP</dt> 
<dd>The volume is a ploop directory</dd>
</dl> <h3>CREATE MODES</h3>
<p>The following constants are useful for the &quot;flags&quot; parameter of the &quot;create&quot; method</p>
<dl> 
<dt>Sys::Virt::StorageVol::CREATE_PREALLOC_METADATA</dt> 
<dd>Preallocate header metadata when creating the volume.</dd> 
<dt>Sys::Virt::StorageVol::CREATE_REFLINK</dt> 
<dd>Perform lightweight reference copy</dd> 
<dt>Sys::Virt::StorageVol::CREATE_VALIDATE</dt> 
<dd>Validate the XML document against schema</dd>
</dl> <h3>DELETE MODES</h3>
<p>The following constants are useful for the &quot;flags&quot; parameter of the &quot;delete&quot; method</p>
<dl> 
<dt>Sys::Virt::StorageVol::DELETE_NORMAL</dt> 
<dd>Do a plain delete without any attempt to scrub data.</dd> 
<dt>Sys::Virt::StorageVol::DELETE_ZEROED</dt> 
<dd>Zero out current allocated blocks when deleting the volume</dd> 
<dt>Sys::Virt::StorageVol::DELETE_WITH_SNAPSHOTS</dt> 
<dd>Delete snapshots associated with the volume</dd>
</dl> <h3>WIPE ALGORITHM CONSTANTS</h3>
<p>The following constants specify the algorithm for erasing data</p>
<dl> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_BSI</dt> 
<dd>9-pass method recommended by the German Center of Security in Information Technologies</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_DOD</dt> 
<dd>4-pass Dod 5220.22-M section, 8-306 procedure</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_GUTMANN</dt> 
<dd>The canonical 35-pass sequence</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_NNSA</dt> 
<dd>4-pass NNSA Policy Letter NAP-14.1-C (XVI-8)</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_PFITZNER7</dt> 
<dd>7-pass random</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_PFITZNER33</dt> 
<dd>33-pass random</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_RANDOM</dt> 
<dd>1-pass random</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_SCHNEIER</dt> 
<dd>7-pass method described by Bruce Schneier in &quot;Applied Cryptography&quot; (1996)</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_ZERO</dt> 
<dd>1-pass, all zeroes</dd> 
<dt>Sys::Virt::StorageVol::WIPE_ALG_TRIM</dt> 
<dd>1-pass, trim all data on the volume by using TRIM or DISCARD</dd>
</dl> <h3>VOLUME RESIZE CONSTANTS</h3>
<p>The following constants control how storage volumes can be resized</p>
<dl> 
<dt>Sys::Virt::StorageVol::RESIZE_ALLOCATE</dt> 
<dd>Fully allocate the extra space required during resize</dd> 
<dt>Sys::Virt::StorageVol::RESIZE_DELTA</dt> 
<dd>Treat the new capacity as a delta to the current capacity</dd> 
<dt>Sys::Virt::StorageVol::RESIZE_SHRINK</dt> 
<dd>Treat the new capacity as an amount to remove from the capacity</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
