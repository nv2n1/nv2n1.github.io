---
title: "rlm_detail(5)"
name: "rlm_detail"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_detail/"
description: "rlm_detail – FreeRADIUS Module"
---

<p>rlm_detail – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_detail</i> module writes radius packets to 'detail' files. It is primarily used for storing accounting information, but can be used in other sections to write packet details as well.</p>
<p>The file format is similar to that of the old Livingston servers, and many 'detail' file parsers should work with FreeRADIUS.</p>
<p>The main configuration items to be aware of are:</p>
<dl> 
<dt>file</dt> 
<dd>The file name in which to store the radius packet records. NOTE: this variable is run through dynamic string expansion, and can include FreeRADIUS variables to create a dynamic filename.</dd>
</dl>
<p> <br/> %{radacctdir}/%{Client-IP-Address}/detail-%Y%m</p>
<p> <br/> This will create one file per month, for each client. <br/> This accomplishes 'file rotation' automatically from <br/> within the server.</p>
<dl> 
<dt>permissions</dt> 
<dd>The file permissions of the file. If omitted, the default is 0600.</dd> 
<dt>locking</dt> 
<dd>This option is set to 'yes' or 'no'. By default it is 'no'. Set this to yes to enable file locking, which is used with the 'radrelay' program.</dd>
</dl> <h2>CONFIGURATION</h2> <pre>modules {
  ...
  detail {
    filename = ${radacctdir}/%{Client-IP-Address}/detail-%Y%m
    permissions = 0600
    dir_permissions = 0755
    locking = no
  }
  ... 
}
  ...
accounting {
 ...
 detail
 ...
}</pre>  <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>accounting,</b> <b>pre_proxy,</b> <b>post_proxy,</b> <b>post_authentication</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Chris Parker, cparker@segv.org</p>
