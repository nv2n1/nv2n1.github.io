---
title: "CAM::PDF::Decrypt(3)"
name: "cam-pdf-decrypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-decrypt/"
description: "CAM::PDF::Decrypt – PDF security helper"
---

<p>CAM::PDF::Decrypt – PDF security helper</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);</code></pre><h2>DESCRIPTION</h2>
<p>This class is used invisibly by CAM::PDF whenever it detects that a document is encrypted. See <b>new()</b>, <b>getPrefs()</b> and <b>setPrefs()</b> in that module.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;new($pdf, $ownerpass, $userpass, $prompt)</dt> 
<dd>Create and validate a new decryption object. If this fails, it will set $CAM::PDF::errstr and return undef. <p>$prompt is a boolean that says whether the user should be prompted for a password on the command line.</p> </dd> 
<dt>$self-&gt;decode_permissions($field)</dt> 
<dd>Given a binary encoded permissions string from a PDF document, return the four individual boolean fields as an array:  <pre>  print boolean
  modify boolean
  copy boolean
  add boolean
    </pre> </dd> 
<dt>$self-&gt;encode_permissions($print, $modify, $copy, $add)</dt> 
<dd>Given four booleans, pack them into a single field in the PDF style that decode_permissions can understand. Returns that scalar.</dd> 
<dt>$self-&gt;set_passwords($doc, $ownerpass, $userpass)</dt> 
 
<dt>$self-&gt;set_passwords($doc, $ownerpass, $userpass, $permissions)</dt> 
<dd>Change the PDF passwords to the specified values. When the PDF is output, it will be encrypted with the new passwords. <p>PERMISSIONS is an optional scalar of the form that decode_permissions can understand. If not specified, the existing values will be retained.</p> <p>Note: we only support writing using encryption version 1, even though we can read encryption version 2 as well.</p> </dd> 
<dt>$self-&gt;encrypt($doc, $string)</dt> 
<dd>Encrypt the scalar using the passwords previously specified.</dd> 
<dt>$self-&gt;decrypt($doc, $string)</dt> 
<dd>Decrypt the scalar using the passwords previously specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
