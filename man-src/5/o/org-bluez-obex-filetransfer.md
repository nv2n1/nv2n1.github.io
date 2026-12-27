---
title: "org.bluez.obex.FileTransfer(5)"
name: "org-bluez-obex-filetransfer"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-filetransfer/"
description: "org.bluez.obex.FileTransfer – BlueZ D-Bus OBEX FileTransfer API documentation"
---

<p>org.bluez.obex.FileTransfer - BlueZ D-Bus OBEX FileTransfer API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.FileTransfer1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>void ChangeFolder(string folder)</h3>
<p>Changes the current folder of the remote device.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void CreateFolder(string folder)</h3>
<p>Creates a new folder in the remote device.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>array{dict} ListFolder()</h3>
<p>Returns a dictionary containing information about the current folder content.</p>
<p>Possible return values:</p> <dl> 
<dt><b>string Name</b></dt> 
<dd>Object name in UTF-8 format.</dd> 
<dt><b>string Type</b></dt> 
<dd>Either &quot;folder&quot; or &quot;file&quot;.</dd> 
<dt><b>uint64 Size</b></dt> 
<dd>Object size or number of items in folder.</dd> 
<dt><b>string Permission</b></dt> 
<dd>Group, owner and other permission.</dd> 
<dt><b>uint64 Modified</b></dt> 
<dd>Last change.</dd> 
<dt><b>uint64 Accessed</b></dt> 
<dd>Last access.</dd> 
<dt><b>uint64 Created</b></dt> 
<dd>Creation date.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict GetFile(string targetfile, string sourcefile)</h3>
<p>Copies the contents of the source file (from remote device) to the target file (on local filesystem).</p>
<p>If an empty target file is given, a name will be automatically generated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict PutFile(string sourcefile, string targetfile)</h3>
<p>Copies the contents of the source file (from local filesystem) to the target file (on remote device).</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void CopyFile(string sourcefile, string targetfile)</h3>
<p>Copies the contents from source file to target file on the remote device.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void MoveFile(string sourcefile, string targetfile)</h3>
<p>Moves a file within the remote device from source file to the target file.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void Delete(string file)</h3>
<p>Deletes the specified file/folder.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl>
