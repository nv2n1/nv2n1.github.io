---
title: "NetSDS::Feature::Kannel(3)"
name: "netsds-feature-kannel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-feature-kannel/"
description: "NetSDS::Feature::Kannel – kannel application feature"
---

<p>NetSDS::Feature::Kannel – kannel application feature</p> <h2>SYNOPSIS</h2>
<pre><code>        # *****************************************
        # Configuration file fragment
        &lt;feature smsgw&gt;
                class = NetSDS::Feature::Kannel
                sendsms_url = http://10.0.1.2:13013/cgi-bin/sendsms
                sendsms_user = netsds
                sendsms_passwd = topsecret
        &lt;/feture&gt;
        
        # *****************************************
        # Application
        
        SMSApp-&gt;run(
                auto_features =&gt; 1,
        );
        package SMSApp;
        
        sub process {
                ...
                $self-&gt;sms-&gt;send(
                        from =&gt; '1234',
                        to =&gt; '380501234567',
                );
        }
        1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Feature::Kannel&quot; module provides pluggable API to Kannel from NetSDS application.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new([...])</b></dt> 
<dd>Constructor  <pre>    my $object = NetSDS::SomeClass-&gt;new(%options);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>NetSDS::Kannel</li> <li>NetSDS::Feature</li> <li>NetSDS::App</li> <li>&lt;http://www.kannel.org/&gt;</li>
</ul> <h2>TODO</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
