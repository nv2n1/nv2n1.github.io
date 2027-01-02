---
title: "NetSDS::Feature(3)"
name: "netsds-feature"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-feature/"
description: "NetSDS::Feature – abstract application feature"
---

<p>NetSDS::Feature – abstract application feature</p> <h2>SYNOPSIS</h2>
<pre><code>        package NetSDS::Feature::DBI;
        use DBI;
        use base 'NetSDS::Feature';
        sub init {
                my ($self) = @_;
                my $dsn = $self-&gt;conf-&gt;{dsn};
                my $user = $self-&gt;conf-&gt;{user};
                my $passwd = $self-&gt;conf-&gt;{passwd};
                $self-&gt;{dbconn} = DBI-&gt;connect($dsn, $user, $passwd);
        }
        # Sample method - DBI::do proxy
        sub do {
                my $self = shift @_;
                return $self-&gt;{dbconn}-&gt;do(@_);
        }
        1;</code></pre><h2>DESCRIPTION</h2>
<p>Application &quot;features&quot; are Perl5 packages with unified API for easy integration of some functionality into NetSDS applications infrastructure.</p>
<p>&quot;NetSDS::Feature&quot; module contains superclass for application features providing the following common feature functionality:</p>

<pre>        * class construction
        * initialization stub
        * logging
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>create($app, </b><b>$conf</b><b>)</b> - feature constructor</dt> 
 
<dt><b>init()</b> - feature initialization</dt> 
<dd>This method should be rewritten with feature functionality implementation. It's possibly to use application and configuration handlers at this time. <p>Example:</p>  <pre>        sub init {
                my ($self) = @_;
                $self-&gt;{answer} = $self-&gt;conf-&gt;{answer} || '42';
                my $pid = $self-&gt;app-&gt;pid();
                if ($self-&gt;app-&gt;daemon()) {
                        $self-&gt;log(&quot;info&quot;, &quot;Seems we are in a daemon mode&quot;);
                }
        }
    </pre> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>app()</b> - application object</dt> 
<dd>This method allows to use application methods and properties.  <pre>        print &quot;Feature included from app: &quot; . $self-&gt;app-&gt;name;
    </pre> </dd> 
<dt><b>conf()</b> - feature configuration</dt> 
<dd>This method provides access to feature configuration.</dd> 
<dt><b>log($level, </b><b>$message</b><b>)</b> - implements logging</dt> 
<dd>Example:  <pre>        # Write log message
        $self-&gt;log(&quot;info&quot;, &quot;Application does something interesting.&quot;);
    </pre> <p>See NetSDS::Logger documentation for details.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See &quot;samples/app_features.pl&quot; script.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>NetSDS::App</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
