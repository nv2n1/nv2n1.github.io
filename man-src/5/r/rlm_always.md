---
title: "rlm_always(5)"
name: "rlm_always"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_always/"
description: "rlm_always – FreeRADIUS Module"
---

<p>rlm_always – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_always</i> module provides a simple way to &quot;always&quot; return a value during the processing of a configuration section.</p>
<p>The main configuration item is <i>rcode</i>, which sets the return code that this instantiation of the module will return. The default, if none specified, is 'fail'.</p>
<p>The valid options for rcode are as follows:</p> <dl> 
<dt>reject</dt> 
<dd>reject the user;</dd>
</dl>
<dl> 
<dt>fail</dt> 
<dd>a failure has occurred;</dd> 
<dt>ok</dt> 
<dd>success;</dd> 
<dt>handled</dt> 
<dd>the request has been handled: processing should be stopped and the response sent;</dd> 
<dt>invalid</dt> 
<dd>request is invalid;</dd> 
<dt>userlock</dt> 
<dd>the user account has been locked out;</dd> 
<dt>notfound</dt> 
<dd>the user account cannot be found;</dd> 
<dt>noop</dt> 
<dd>no-op: nothing has happened;</dd> 
<dt>updated</dt> 
<dd>the request has been updated.</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt>rcode = &lt;code&gt;</dt> 
<dd>This module will always return with the code specified, as listed in the table above. If unspecified, the default is 'fail'.</dd> 
<dt>simulcount = &lt;n&gt;</dt> 
<dd>If this module is used in the session{} section, the simulcount option simulates the user having 'n' current sessions. The default is to not override the number of sessions.</dd> 
<dt>mpp = &lt;yes|no&gt;</dt> 
<dd>If set to yes, and this module is used in the session{} section, this simulates the user having multilink sessions. The default is 'no'.</dd>
</dl> <h2>EXAMPLE</h2> <pre>modules {
  ...
  # instantiate the &quot;always&quot; module with the name &quot;ok&quot;
  always ok {
	# return code for this instantiation is &quot;ok&quot;:
	rcode = ok
  }
  ...
}

authorize {
  ...
  redundant {
     sql1          # try to find the user in sql1
     sql2          # try to find the user in sql2
     # the default here would be to fail, but...
     ok            # if still not found, it's OK.
  }
  ...
}</pre>  <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>authentication,</b> <b>postauthentication,</b> <b>preaccounting,</b> <b>accounting,</b> <b>preproxy,</b> <b>postproxy</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/mods-available/always</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5), <b><a href="/docs/linux/man/5-unlang/">unlang</a></b>(5)</p>
<p>Further details of how module return codes operate can be found at &lt;http://wiki.freeradius.org/config/Fail-over&gt;.</p> <h2>AUTHOR</h2>
<p>Chris Parker &lt;cparker@segv.org&gt;, Matthew Newton &lt;matthew@newtoncomputing.co.uk&gt;.</p>
