---
title: "rlm_realm(5)"
name: "rlm_realm"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_realm/"
description: "rlm_realm – FreeRADIUS Module"
---

<p>rlm_realm – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_realm</i> module parses the User-Name attribute into a User section and a Realm section. This is used primarily in a proxy situation, however, Realms can also be used locally to provide different service profiles based on the Realm being used.</p>
<p>The main configuration items to be aware of are:</p>
<dl> 
<dt>format</dt> 
<dd>This can be either 'prefix' or 'suffix'. It specifies whether the Realm is before or after the User portion in the User-Name string.</dd> 
<dt>delimiter</dt> 
<dd>A single character in quotes, which is used as the delimiting character that separates the Realm and User sections of the string.</dd> 
<dt>ignore_default</dt> 
<dd>This is set to either 'yes' or 'no'. If set to 'yes', this will prevent the module instance from matching a realm against the DEFAULT entry. This may be useful if you have multiple realm module instances. The default is 'no'.</dd> 
<dt>ignore_null</dt> 
<dd>This is set to either 'yes' or 'no'. If set to 'yes', this will prevent the module instance from matching a realm against the NULL entry. This may be useful if you have multiple realm module instances. The default is 'no'.</dd>
</dl>
<p>This module parses the realm from the User-Name attribute according to the instance configuration, and then performs a lookup to find a matching realm in the '/etc/freeradius/3.0/proxy.conf' file. Depending on the configuration of the Realm as matched in the file, the username may be rewritten in a 'stripped' format, or with the Realm portion removed. In either case, a Realm attribute is created and added to the packet on a match, which can be used by other modules.</p> <h2>CONFIGURATION</h2> <pre>modules {
  ... stuff here ...

  # useranme@realm syntax
  realm suffix {
    format = suffix
    delimiter = &quot;@&quot;
  }

   # realm/username syntax
   realm prefix {
    format = prefix
    delimiter = &quot;/&quot;
  }

  ... stuff here ...
}</pre>  <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>pre-accounting</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf,</i> <i>/etc/freeradius/3.0/proxy.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5), <b>proxy.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Chris Parker, cparker@segv.org</p>
