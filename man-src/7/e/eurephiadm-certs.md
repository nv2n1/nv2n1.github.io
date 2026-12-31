---
title: "eurephiadm-certs(7)"
name: "eurephiadm-certs"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-certs/"
description: "eurephiadm-certs – Certificate management for eurephia"
---

<p><b>eurephiadm-certs - Certificate management for</b> <b>eurephia</b></p> <h2>DESCRIPTION</h2>
<p>Available modes for the certificate command are:</p>
<dl> 
<dt><b>-A</b> | <b>--add</b></dt> 
<dd>Register a new certificate</dd> 
<dt><b>-D</b> | <b>--delete</b></dt> 
<dd>Delete a registered certificate</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all registered certificates</dd>
</dl>
<p><b>-h</b> | <b>--help</b> &lt;mode&gt; <br/> Help about a specific mode</p> <h2>LIST MODE</h2>
<p>The list mode will list all registered certificates. It accepts one parameter:</p>
<dl> 
<dt><b>-S</b> | <b>--sort</b> &lt;sort key&gt;</dt> 
<dd>Decide the sort order of the certificate list</dd>
</dl>
<p>Available sort keys are:</p>
<dl> 
 
<dd><b>certid</b> <br/> Numeric certificate ID</dd> 
 
<dd><b>depth</b> <br/> Certificate depth</dd> 
 
<dd><b>digest</b> <br/> Certificate SHA1 digest</dd> 
 
<dd><b>cname</b> <br/> Certificate Common Name field</dd> 
 
<dd><b>org</b> <br/> Certificate organisation field</dd> 
 
<dd><b>email</b> <br/> Certificate e-mail address field</dd> 
 
<dd><b>registered</b> <br/> When the certificate was registered in eurephia.</dd>
</dl> <h2>ADD MODE</h2>
<p>The add mode will register a new certificate.</p>
<dl> 
<dt><b>-d</b> | <b>--depth</b></dt> 
<dd>Certificate depth, required.</dd> 
<dt><b>-D</b> | <b>--digest</b></dt> 
<dd>SHA1 fingerprint/digest of the new certificate</dd> 
<dt><b>-C</b> | <b>--common-name</b></dt> 
<dd>Common name (CN) field of the certificate</dd> 
<dt><b>-O</b> | <b>--organisation</b></dt> 
<dd>Organisation (O) field of the certificate</dd> 
<dt><b>-E</b> | <b>--email</b></dt> 
<dd>e-mail address (emailAddress) of the certificate</dd>
</dl>
<p>Usually the certificate depth value needs to be 0, if you are registering user account certificates. CA certificates usually have a value bigger than 0.</p>
<p>If you have the certificate file available, you can use the following options to retrieve the needed information directly from a certificate file.</p>
<dl> 
<dt><b>-f</b> | <b>--certfile</b></dt> 
<dd>File name of the certificate file.</dd> 
<dt><b>-p</b> | <b>--pkcs12</b></dt> 
<dd>If the file is in PKCS#12 format.</dd>
</dl>
<p>The default format is PEM format, unless <b>--pkcs12</b> is given. These two options cannot be used together with <b>-D</b>, <b>-C</b>, <b>-O</b> or <b>-E</b>. But the certificate depth must be given to indicate the certificate depth.</p> <h2>DELETE MODE</h2>
<p>The delete mode will remove a certificate from the certificate database.</p>
<dl> 
<dt><b>-i</b> | <b>--certid</b></dt> 
<dd>Indicates a unique certificate ID</dd> 
<dt><b>-d</b> | <b>--digest</b></dt> 
<dd>A unique SHA1 fingerprint/digest value</dd> 
<dt><b>-C</b> | <b>--common-name</b></dt> 
<dd>Common Name (CN) field of a certificate</dd> 
<dt><b>-O</b> | <b>--organisation</b></dt> 
<dd>Organisation (O) field of a certificate</dd> 
<dt><b>-E</b> | <b>--email</b></dt> 
<dd>e-mail address (emailAddress) of a certificate</dd>
</dl>
<p>You can use any of these parameters to indicate a search criteria for the certificate (or certificates) you want to delete. You will be provided with a list over certificates which matches your search criteria and you will need to approve the deletion of the matching certificate(s).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-users/">eurephiadm-users</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-usercerts/">eurephiadm-usercerts</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
