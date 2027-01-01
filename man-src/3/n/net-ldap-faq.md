---
title: "Net::LDAP::FAQ(3)"
name: "net-ldap-faq"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-faq/"
description: "Net::LDAP::FAQ – Frequently Asked Questions about Net::LDAP"
---

<p>Net::LDAP::FAQ – Frequently Asked Questions about Net::LDAP</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Net::LDAP::FAQ</code></pre><h2>DESCRIPTION</h2>
<p>This document serves to answer the most frequently asked questions on both the perl-ldap Mailing List and those sent to Graham Barr.</p>
<p>The latest version of this FAQ can be found at</p>

<pre> http://ldap.perl.org/FAQ.html
</pre> <h2>GENERAL</h2> <h3>What is perl-ldap?</h3>
<p>perl-ldap is the distribution name. The perl-ldap distribution contains the Net::LDAP modules.</p> <h3>Why another Perl LDAP implementation?</h3>
<p>perl-ldap's goal is to be as portable as possible. It does this by being implemented completely in Perl. So basically anywhere that Perl runs perl-ldap will run. This is not true for other implementations which require a C compiler.</p> <h3>Where can I get it?</h3>
<p>Perl-ldap is available from CPAN. You can find the released versions at:</p>

<pre> http://search.cpan.org/dist/perl-ldap/
</pre> <h3>Is there a web page for perl-ldap?</h3>
<p>Yes there is at http://ldap.perl.org/</p> <h3>Is there a mailing list?</h3>
<p>Yes there is at perl-ldap@perl.org</p>
<p>You can subscribe to this list by mailing perl-ldap-subscribe@perl.org</p> <h3>Is the mailing list archived?</h3>
<p>Yes, at http://nntp.perl.org/group/perl.ldap</p>
<p>Archives with messages before we switched to using perl.org can be found at</p>

<pre> http://marc.theaimsgroup.com/?l=perl-ldap-dev
</pre>
<p>There is also an archive of the perl-ldap mailing list at</p>

<pre> http://www.xray.mpe.mpg.de/mailing-lists/perl-ldap/
</pre>
<p>which also has messages from before the move.</p> <h3>Is there any online documentation?</h3>
<p>Yes. perl-ldap has online documentation at</p>

<pre> http://ldap.perl.org/
</pre>
<p>which will have the latest documentation available.</p> <h3>Is there a public repository?</h3>
<p>Yes, there is a public Git repository at</p>

<pre> https://github.com/perl-ldap/perl-ldap
</pre> <h3>Can I get perl-ldap from the public Git repository?</h3>
<p>Yes, anyone can pull perl-ldap from the public Git repository on GitHub.</p>
<p>There are several ways this can be done - see below.</p>
<dl> 
<dt>CPAN</dt> 
<dd>You can download it from CPAN by following the &quot;Download&quot; link on:  <pre> http://search.cpan.org/dist/perl-ldap/
    </pre> <p>Example;</p>  <pre> http://search.cpan.org/CPAN/authors/id/M/MA/MARSCHAP/perl-ldap-0.54.tar.gz
    </pre> </dd> 
<dt>Git - fork on GitHub</dt> 
<dd>If you have an account on GitHub (there's a free variant), you can easily fork the perl-ldap repository on GitHub. When logged on to GitHub, navigate to the perl-ldap repository  <pre> https://github.com/perl-ldap/perl-ldap
    </pre> <p>and simply click on the &quot;Fork&quot; button near the top-right corner.</p> </dd> 
<dt>Git - clone repository</dt> 
<dd>You can download latest development version of perl-ldap from GitHub by cloning the repository using the command:  <pre> git clone https://github.com/perl-ldap/perl-ldap.git
    </pre> <p>This command will create a directory named 'perl-ldap' in your current directory containing a local clone of the repository.</p> <p>Keeping your local repository in sync with perl-ldap's GitHub repository is easy:</p>  <pre>  cd perl-ldap
  git pull
    </pre> </dd> 
<dt>Web page</dt> 
<dd>Most of the time there is a URL link on the perl-ldap home page on ldap.perl.org that points to the latest released version of perl-ldap. Due to the fact that humans must update the web page to point to a new release it sometimes does not get updated as quickly as it should.</dd>
</dl> <h3>What is Git?</h3>
<p>Git (see http://git-scm.com) is a distributed version control system designed to keep track of source changes made by groups of developers working on the same files, allowing them to stay in sync with each other as each individual chooses.</p> <h2>LDAP AND DIRECTORY TERMINOLOGY.</h2>
<p>In order to help the user understand the perl-ldap module better some key LDAP terminology is defined here.</p> <h3>What is a directory?</h3>
<p>A directory is a special purpose hierarchical database that usually contains typed information such as text strings, binary data, or X.509 certificates.</p> <h3>What is LDAP?</h3>
<p>LDAP stands for Lightweight Directory Access Protocol. The word <i>Protocol</i> is the key word in the definition given in the preceding sentence, LDAP is <i>NOT</i> hardware or software. It is a protocol that defines how a client and server will communicate with one another.</p>
<p>The Lightweight Directory Access Protocol is defined in a series of Requests For Comments, better known as RFCs. The RFCs can be found on the Internet at http://www.ietf.org/ (the master repository) and many other places. There's a link to all the LDAP-related RFCs at perl-ldap's web site, http://ldap.perl.org/rfc.html. Some of the more important RFC numbers are RFC 4510 - 4519 for LDAP (previously called LDAPv3) and the historic RFC 1777 for LDAPv2.</p> <h3>What is a LDAP Directory?</h3>
<p>In the strictest terms of the definition there is no such thing as a LDAP directory. To be practical about this situation every day directory professionals refer to their directory as &quot; a LDAP directory&quot; because it is easy to say and it does convey the type of protocol used to communicate with their directory. Using this definition a LDAP directory is a directory whose server software conforms to the Lightweight Directory Access Protocol when communicating with a client.</p> <h3>What is an Entry?</h3>
<p>The traditional directory definition of a directory object is called an Entry. Entries are composed of attributes that contain the information to be recorded about the object.</p>
<p>(An entry in LDAP is somewhat analogous to a record in a table in an SQL database, but don't get too hung up about this analogy!)</p>
<p>Entries are held in an upside-down tree structure. Entries can therefore contain subordinate entries, and entries <b>must</b> have one direct superior entry.</p>
<p>Entries with subordinate entries are called 'non-leaf' entries.</p>
<p>Entries without subordinate entries are called 'leaf' entries.</p>
<p>An entry's direct superior entry is called the entry's 'parent'.</p>
<p>'Non-leaf' entries are also said to have 'child' entries.</p> <h3>What is an attribute?</h3>
<p>The entry(s) in a directory are composed of attributes that contain information about the object. Each attribute has a type and can contain one or more values.</p>
<p>For example:</p>

<pre>  cn=Road Runner
</pre>
<p>is an attribute with a type named &quot;cn&quot;, and one value.</p>
<p>Each attribute is described by a 'syntax' which defines what kind of information can be stored in the attributes values. Trying to store a value that doesn't conform to the attribute's syntax will result in an error.</p>
<p>For example:</p>

<pre>  jpegPhoto=unknown
</pre>
<p>is not permitted by the directory, because jpegPhotos may only contain JPEG-formatted images.</p>
<p>Most syntaxes used in LDAP however describe text strings rather than binary objects (like JPEGs or certificates.)</p>
<p>In LDAPv3 most of these syntaxes support Unicode encoded using UTF-8. Because the Net::LDAP modules do not change the strings that you pass in as attribute values (they get sent to the LDAP server as-is) to use accented characters you simply need to encode your strings in UTF-8. There are modules on CPAN that will help you here.</p>
<p>Note that LDAPv2 servers used something called T.61 instead of Unicode and UTF-8. Most servers do not implement T.61 correctly, and it is recommended that you use LDAPv3 instead.</p>
<p>Attributes may also be searched. The algorithms used to perform different kinds of searches are described by the attribute's 'matching rules'. Some matching rules are case-sensitive and some are case-insensitive, for example. Sometimes matching rules aren't defined for a particular attribute: there's no way to search for jpegPhotos that contain a substring!</p>
<p>You can examine all of a server's attribute definitions by reading the schema from the server.</p> <h3>What is an object class?</h3>
<p>An object class is the name associated with a group of attributes that <b>must</b> be present in an entry, and the group of attributes that <b>may</b> also be present in an entry.</p>
<p>Object classes may be derived (subclassed) from other object classes. For example the widely used 'inetOrgPerson' object class is derived from 'organizationalPerson', which is itself derived from 'person' which is itself derived from 'top'.</p>
<p>Every entry has an attribute called 'objectClass' that lists all the names of object classes (and their superclasses) being used with the entry.</p>
<p>You can examine all of a server's objectclass definitions by reading the schema from the server.</p> <h3>What is a Distinguished Name (DN)?</h3>
<p>Every entry in a directory has a Distinguished Name, or DN. It is a unique Entry identifier throughout the complete directory. No two Entries can have the same DN within the same directory.</p>
<p>Examples of DNs:</p>

<pre> cn=Road Runner, ou=bird, dc=cartoon, dc=com
 ou=bird, dc=cartoon, dc=com
 dc=cartoon, dc=com
 dc=com
</pre> <h3>What is a Relative Distinguished Name?</h3>
<p>Every DN is made up of a sequence of Relative Distinguished Names, or RDNs. The sequences of RDNs are separated by commas (,). In LDAPv2 semi-colons (;) were also allowed. There can be more than one identical RDN in a directory, but they must have different parent entries.</p>
<p>Technically, an RDN contains attribute-value assertions, or AVAs. When an AVA is written down, the attribute name is separated from the attribute value with an equals (=) sign.</p>
<p>Example of a DN:</p>

<pre> cn=Road Runner,ou=bird,dc=cartoon,dc=com
 RDNs of the proceeding DN:
 RDN =&gt; cn=Road Runner
 RDN =&gt; ou=bird
 RDN =&gt; dc=cartoon
 RDN =&gt; dc=com
</pre>
<p>RDNs can contain multiple attributes, though this is somewhat unusual. They are called multi-AVA RDNs, and each AVA is separated in the RDN from the others with a plus sign (+).</p>
<p>Example of a DN with a multi-AVA RDN:</p>

<pre> cn=Road Runner+l=Arizona,ou=bird,dc=cartoon,dc=com
</pre> <h3>Where is an entry's name held?</h3>
<p>Entries do <b>not</b> contain their DN. When you retrieve an entry from a search, the server will tell you the DN of each entry.</p>
<p>On the other hand, entries <b>do</b> contain their RDN. Recall that the RDN is formed from one or more attribute-value assertions (AVAs); each entry must contain all the attributes and values in the RDN.</p>
<p>For example the entry:</p>

<pre> cn=Road Runner+l=Arizona,ou=bird,dc=cartoon,dc=com
</pre>
<p><b>must</b> contain a 'cn' attribute containing at least the value &quot;Road Runner&quot;, <b>and</b> an 'l' attribute containing at least the value &quot;Arizona&quot;.</p>
<p>The attributes used in the RDN may contain additional values, but the entry still only has one DN.</p> <h3>What is a search base?</h3>
<p>A search base is a Distinguished Name that is the starting point of search queries.</p>
<p>Example of a DN:</p>

<pre> cn=Road Runner,ou=bird,dc=cartoon,dc=com
</pre>
<p>Possible search base(s) for the proceeding DN:</p>

<pre> Base =&gt; cn=Road Runner,ou=bird,dc=cartoon,dc=com
 Base =&gt; ou=bird,dc=cartoon,dc=com
 Base =&gt; dc=cartoon,dc=com
 Base =&gt; dc=com
</pre>
<p>Setting the search base to the lowest possible branch of the directory will speed up searches considerably.</p> <h3>What is the difference between a LDAP server and a relational database?</h3>
<p>The most basic difference is that a directory server is a specialized database designed to provide fast searches. While a relational database is optimized for transactions (where a series of operations is counted as 1, thus if one of the steps fails, the RDBMS can roll-back to the state it was in before you started).</p>
<p>Directories also typically are hierarchical in nature (RDBMS is typically flat, but you can implement a hierarchy using tables and queries), networkable, distributed and replicated.</p>
<p>LDAP provides an open-standard to a directory service.</p>
<p>Typically we use LDAP for email directories (all popular email clients provide an LDAP client now) and authorization services (authentication and access control).</p>
<p>You could use a RDBMS for these types of queries but there's no set standard, in particular over TCP/IP to connect to databases over the network. There's language specific protocols (like Perl's DBI and Java's JDBC) that hide this problem behind an API abstraction, but that's not a replacement for a standard access protocol.</p>
<p>LDAP is starting to be used on roles traditionally played by RDBMS in terms of general data management because it's easier to setup a LDAP server (once you understand the basic nomenclature) and you don't need a DBA to write your queries and more importantly all LDAP servers speak the same essential protocol, thus you don't have to fuss with a database driver trying to connect it to the Internet. Once you have an LDAP server up and running, it's automatically available over the 'net. It's possible to connect to a LDAP server from a variety of mechanisms, including just about every possible programming language.</p>
<p>More information on this topic can be found on the following URLs;</p>

<pre> http://www.openldap.org/faq/data/cache/378.html
 http://www.isode.com/whitepapers/ic-6055.html
</pre> <h3>What is the difference between a ldap reference and a ldap referral?</h3>
<p>A referral is returned when the <b>entire</b> operation must be resent to another server.</p>
<p>A continuation reference is returned when <b>part</b> of the operation must be resent to another server.</p>
<p>See RFC 4511 section 4.5.3 for more details.</p> <h2>perl-ldap INSTALLATION</h2> <h3>How do I install perl-ldap?</h3>
<p>To install the modules that are in the perl-ldap distribution follow the same steps that you would for most other distributions found on CPAN, that is</p>

<pre>   # replace 0.62 with the version you have
   gunzip perl-ldap-0.62.tar.gz
   tar xvf perl-ldap-0.62.tar
   cd perl-ldap-0.62
   perl Makefile.PL
   make
   make test
   make install
</pre> <h3>But I do not have make, how can I install perl-ldap?</h3>
<p>Well as luck would have it the modules in perl-ldap do not do anything complex, so a simple copy is enough to install. First run</p>

<pre>  perl -V
</pre>
<p>This will output information about the version of Perl you have installed. Near the bottom you will find something like</p>

<pre>  @INC:
    /usr/local/lib/perl/5.18.2
    /usr/local/share/perl/5.18.2
    /usr/lib/perl5
    /usr/share/perl5
    /usr/lib/perl/5.18
    /usr/share/perl/5.18
    /usr/local/lib/site_per
</pre>
<p>This is a list of directories that Perl searches when it is looking for a module. The directory you need is the site_perl directory, but without the system architecture name, in this case it is &quot;/usr/local/lib/site_perl&quot;. The files required can then be installed with</p>

<pre>   # replace 0.62 with the version you have
   gunzip perl-ldap-0.62.tar.gz
   tar xvf perl-ldap-0.62.tar
   cd perl-ldap-0.62/lib
   cp -r * /usr/local/lib/site_perl
</pre> <h3>How can I load perl-ldap into an ActiveState Perl installation?</h3>
<p>There are several ways that perl-ldap can be installed into an ActiveState Perl tree.</p>
<dl> 
<dt>1.</dt> 
<dd>The ActiveState ppm command can be used to install perl-ldap. When a new version of perl-ldap is released, it takes ActiveState a period of time to get the new release into the ActiveState ppm system.</dd> 
<dt>2.</dt> 
<dd>If the user has nmake installed, the user can do a normal Perl module install using nmake instead of make.</dd> 
<dt>3.</dt> 
<dd>If the user does not have nmake or make, the user can install perl-ldap using the install-nomake script by issuing the following command.  <pre> perl install-nomake
    </pre> <p>The install-nomake script can be used on any system that does not have make installed.</p> </dd>
</dl> <h3>What other modules will I need?</h3>
<p>perl-ldap uses other Perl modules. Some are required, but some are optional (i.e. required to use certain features only).</p>
<p>If you are using a Linux system, many of the distributions have packages that you can install using the distribution's package management tools (e.g. apt, rpm, ...).</p>
<p>Alternatively, you may use your favorite web search engine to find the package that you need.</p>
<dl> 
<dt>Convert::ASN1</dt> 
<dd>This module converts between Perl data structures and ASN.1, and is required for perl-ldap to work. <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=Convert::ASN1</p> </dd> 
<dt>OpenSSL and IO::Socket::SSL</dt> 
<dd>If you want to use encrypted connections, either via start_tls or LDAPS connections, you will need this module and the OpenSSL software package. <p>You can obtain the latest release of IO::Socket::SSL from <br/> http://search.cpan.org/search?module=IO::Socket::SSL</p> <p>You can obtain the latest release of OpenSSL from <br/> http://www.openssl.org/</p> </dd> 
<dt>IO::Socket::INET6</dt> 
<dd>For connecting to LDAP servers via IPv6, IO::Socket::INET6 is required. Its presence is detected at runtime, so that perl-ldap can be installed without it, and automatically gains IPv6 support as soon as IO::Socket::INET6 gets installed. <p>You can obtain the latest releases from <br/> http://search.cpan.org/search?module=IO::Socket::INET6</p> </dd> 
<dt>IO::Socket::IP</dt> 
<dd>This is an alternative to using IO::Socket::INET6. Like that module, it gets detected automatically at runtime. If version 0.20 or higher is installed, is is preferred over IO::Socket::INET6 and IO::Socket::INET for all IP connections. <p>You can obtain the latest releases from <br/> http://search.cpan.org/search?module=IO::Socket::IP</p> </dd> 
<dt>Authen::SASL</dt> 
<dd>This module is optional. You only need to install Authen::SASL if you want to use the SASL authentication methods. <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=Authen::SASL</p> </dd> 
<dt>Digest::MD5</dt> 
<dd>This module is optional. It also requires a C compiler when installing. You only need to install Digest::MD5 if you want to use the SASL DIGEST-MD5 authentication mechanism. <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=Digest::MD5</p> <p>As Digest::MD5 is part of the Perl core modules since Perl 5.7.3, you only need a C compiler if you want to install a version that is newer than the version distributed with your Perl installation.</p> </dd> 
<dt>Digest::HMAC_MD5</dt> 
<dd>This optional module is required only if you want to use the SASL CRAM-MD5 authentication mechanism. <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=Digest::HMAC_MD5</p> </dd> 
<dt>GSSAPI</dt> 
<dd>This optional module is required only if you want to use the SASL GSSAPI authentication mechanism (e.g. for Kerberos authentication). <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=GSSAPI</p> </dd> 
<dt>URI::ldap, URI::ldaps, and URI::ldapi</dt> 
<dd>These modules are optional. You only need to install them if you want to parse ldap://, ldaps:// or ldapi:// URIs using ldap_parse_uri in Net::LDAP::Util. or use LWP::Protocol::ldap, LWP::Protocol::ldaps, or LWP::Protocol::ldapi. <p>You can obtain the latest releases from <br/> http://search.cpan.org/search?module=URI::ldap <br/> http://search.cpan.org/search?module=URI::ldaps <br/> http://search.cpan.org/search?module=URI::ldapi</p> </dd> 
<dt>LWP::Protocol, LWP::MediaTypes, HTTP::Negotiate, and HTTP::Response</dt> 
<dd>These optional modules are needed if you want to use perl-ldap's LWP::Protocol::ldap, LWP::Protocol::ldaps, or LWP::Protocol::ldapi modules. <p>You can obtain the latest releases from <br/> http://search.cpan.org/search?module=LWP::Protocol <br/> http://search.cpan.org/search?module=LWP::MediaTypes <br/> http://search.cpan.org/search?module=HTTP::Negotiate <br/> http://search.cpan.org/search?module=HTTP::Response</p> </dd> 
<dt>JSON</dt> 
<dd>This optional module is required for JSON-formatted output of perl-ldap's LWP::Protocol::ldap, LWP::Protocol::ldaps, or LWP::Protocol::ldapi modules. <p>If you need it, you can obtain the latest releases from <br/> http://search.cpan.org/search?module=JSON</p> </dd> 
<dt>Time::Local</dt> 
<dd>This module is optional, and only required if you want to convert between UNIX time and generalizedTime using the functions provided in Net::LDAP::Util.</dd> 
<dt>XML::SAX and XML::SAX::Writer</dt> 
<dd>If you want to parse or write DSMLv1 documents with Net::LDAP::DSML to you will need these optional modules. <p>You can obtain the latest releases from <br/> http://search.cpan.org/search?module=XML::SAX <br/> http://search.cpan.org/search?module=XML::SAX::Writer</p> </dd> 
<dt>ResourcePool::Factory::Net::LDAP</dt> 
<dd>If you want to use failover the ResourcePool::Factory::Net::LDAP Perl module provides methods to do this. <p>You can obtain the latest release from <br/> http://search.cpan.org/search?module=ResourcePool::Factory::Net::LDAP</p> </dd>
</dl> <h2>USING NET::LDAP</h2> <h3>How do I connect to my server?</h3>
<p>The connection to the server is created when you create a new Net::LDAP object, e.g.</p>

<pre>  $ldap = Net::LDAP-&gt;new($server);
</pre> <h3>Net::LDAP-&gt;new sometimes returns undef, why?</h3>
<p>The constructor will return undef if there was a problem connecting to the specified server. Any error message will be available in $@</p> <h3>What is the proper format of the bind DN?</h3>
<p>The DN used to bind to a directory is a FULLY QUALIFIED DN. The exact structure of the DN will depend on what data has been stored in the server.</p>
<p>The following are valid examples.</p>

<pre>  uid=clif,ou=People,dc=umich,dc=edu
  cn=directory manager,ou=admins,dc=umich,dc=edu
</pre>
<p>In some servers the following would be a valid fully qualified DN of the directory manager.</p>

<pre>  cn=directory manager
</pre> <h3>How can I tell when the server returns an error, <b>bind()</b> always returns true?</h3>
<p>Most methods in Net::LDAP return a Net::LDAP::Message object, or a sub-class of that. This object will hold the results from the server, including the result code.</p>
<p>So, for example, to determine the result of the bind operation.</p>

<pre>  $mesg = $ldap-&gt;bind( $dn, password =&gt; $passwd );
  if ( $mesg-&gt;code ) {
    # Handle error codes here
  }
</pre> <h3>How can I set the LDAP version of a connection to my LDAP server?</h3>
<p>This is done by adding the version option when connecting or binding to the LDAP server.</p>
<p>For example;</p>

<pre>  $ldap = Net::LDAP-&gt;new( $server, version =&gt; 3 );
</pre>
<p>or</p>

<pre>  $mesg = $ldap-&gt;bind( $dn, password =&gt; $passwd, version =&gt; 3 );
</pre>
<p>Valid version numbers are 2 and 3. As of perl-ldap 0.27 the default LDAP version is 3.</p> <h3>I did a search on my directory using the 'search' method. Where did the results go?</h3>
<p>Your search results are stored in a 'search object'. Consider the following:</p>

<pre> use Net::LDAP;
 $ldap = Net::LDAP-&gt;new('ldap.acme.com') or die &quot;$@&quot;;
 $mesg = $ldap-&gt;search(
                       base   =&gt; &quot;o=acme.com&quot;,
                       filter =&gt; &quot;uid=jsmith&quot;,
                      );
</pre>
<p>$mesg is a search object. It is a reference blessed into the Net::LDAP::Search package. By calling methods on this object you can obtain information about the result and also the individual entries.</p>
<p>The first thing to check is if the search was successful. This is done with the method $mesg-&gt;code. This method will return the status code that the server returned. A success will yield a zero value, but there are other values, some of which could also be considered a success. See Net::LDAP::Constant</p>

<pre>  use Net::LDAP::Util qw(ldap_error_text);
  die ldap_error_text($mesg-&gt;code)
    if $mesg-&gt;code;
</pre>
<p>There are two ways in which you can access the entries. You can access then with an index or you can treat the container like a stack and shift each entry in turn. For example</p>

<pre>  # as an array
  # How many entries were returned from the search
  my $max = $mesg-&gt;count;
  for (my $index = 0 ; $index &lt; $max ; $index++) {
    my $entry = $mesg-&gt;entry($index);
    # ...
  }
  # or as a stack
  while (my $entry = $mesg-&gt;shift_entry) {
    # ...
  }
</pre>
<p>In each case $entry is an entry object. It is a reference blessed into the Net::LDAP::Entry package. By calling methods on this object you can obtain information about the entry.</p>
<p>For example, to obtain the DN for the entry</p>

<pre>  $dn = $entry-&gt;dn;
</pre>
<p>To obtain the attributes that a given entry has</p>

<pre>  @attrs = $entry-&gt;attributes;
</pre>
<p>And to get the list of values for a given attribute</p>

<pre>  @values = $entry-&gt;get( 'sn' );
</pre>
<p>And to get the first of the values for a given attribute</p>

<pre>  $values = $entry-&gt;get( 'cn' );
</pre>
<p>One thing to remember is that attribute names are case insensitive, so 'sn', 'Sn', 'sN' and 'SN' are all the same.</p>
<p>So, if you want to print all the values for the attribute 'ou' then this is as simple as</p>

<pre>  foreach ($entry-&gt;get_value( 'ou' )) {
      print $_,&quot;\n&quot;;
    }
</pre>
<p>Now if you just want to print all the values for all the attributes you can do</p>

<pre>  foreach my $attr ($entry-&gt;attributes) {
    foreach my $value ($entry-&gt;get_value($attr)) {
      print $attr, &quot;: &quot;, $value, &quot;\n&quot;;
    }
  }
</pre> <h3>How do I limit the scope of a directory search?</h3>
<p>You limit the scope of a directory search by setting the scope parameter of search request. Consider the following:</p>

<pre> use Net::LDAP;
 $ldap = Net::LDAP-&gt;new('ldap.acme.com') or die &quot;$@&quot;;
 $mesg = $ldap-&gt;search(
                       base   =&gt; &quot;o=acme.com&quot;,
                       scope  =&gt; 'sub',
                       filter =&gt; &quot;uid=jsmith&quot;,
                      );
</pre>
<p>Values for the scope parameter are as follows.</p>
<dl> 
<dt>base</dt> 
<dd>Search only the base object.</dd> 
<dt>one</dt> 
<dd>Search the entries immediately below the base object.</dd> 
<dt>sub</dt> 
 
<dt>subtree</dt> 
<dd>Search the whole tree below (and including) the base object. This is the default.</dd> 
<dt>children</dt> 
<dd>Search the whole subtree below the base object, excluding the base object itself. <p>Note: <i>children</i> scope requires LDAPv3 subordinate feature extension.</p> </dd>
</dl> <h2>GETTING SEARCH RESULTS</h2>
<p>There are two ways of retrieving the results of a requested LDAP search; inline and by using a callback subroutine.</p> <h3>USING THE INLINE APPROACH</h3>
<p>Using the inline approach involves requesting the data and then waiting for all of the data to be returned before the user starts processing the data.</p>
<p>Example:</p>

<pre> use Net::LDAP;
 $ldap = Net::LDAP-&gt;new('ldap.acme.com') or die &quot;$@&quot;;
 $mesg = $ldap-&gt;search(
                       base   =&gt; &quot;o=acme.com&quot;,
                       scope  =&gt; 'sub',
                       filter =&gt; &quot;sn=smith&quot;,
                      );
 #
 # At this point the user can get the returned data as an array
 # or as a stack.
 # In this example we will use an array
 # How many entries were returned from the search
 my $max = $mesg-&gt;count;
 for (my $index = 0 ; $index &lt; $max ; $index++)
 {
   my $entry = $mesg-&gt;entry($index);
   my $dn = $entry-&gt;dn; # Obtain DN of this entry
   @attrs = $entry-&gt;attributes; # Obtain attributes for this entry.
   foreach my $var (@attrs)
   {
     #get a list of values for a given attribute
     $attr = $entry-&gt;get_value( $var, asref =&gt; 1 );
     if ( defined($attr) )
     {
       foreach my $value ( @$attr )
       {
         print &quot;$var: $value\n&quot;;  # Print each value for the attribute.
       }
     }
   }
 }
</pre>
<p>As you can see the example is straightforward, but there is one drawback to this approach. You must wait until all entries for the request search to be returned before you can process the data. If there several thousand entries that match the search filter this could take quite a long time period.</p> <h3>USING THE CALLBACK SUBROUTINE APPROACH</h3>
<p>Using the callback approach involves requesting the data be sent to a callback subroutine as each entry arrives at the client.</p>
<p>A callback is just a subroutine that is passed two parameters when it is called, the mesg and entry objects.</p>
<p>Example:</p>

<pre> use Net::LDAP;
 $ldap = Net::LDAP-&gt;new('ldap.acme.com') or die &quot;$@&quot;;
 $mesg = $ldap-&gt;search(
                       base   =&gt; &quot;o=acme.com&quot;,
                       scope  =&gt; 'sub',
                       filter =&gt; &quot;sn=smith&quot;,
                       callback =&gt; \&amp;callback,
                      );
 #
 # At this point the user needs to check the status of the
 # ldap search.
 #
 if ( $mesg-&gt;code )
 {
    $errstr = $mesg-&gt;code;
    print &quot;Error code:  $errstr\n&quot;;
    $errstr = ldap_error_text($errstr);
    print &quot;$errstr\n&quot;;
 }
 sub callback
 {
 my ( $mesg, $entry) = @_;
   #
   # First you must check to see if something was returned.
   # Last execution of callback subroutine will have no
   # defined entry and mesg object
   #
   if ( !defined($entry) )
   {
     print &quot;No records found matching filter $match.\n&quot;
     if ($mesg-&gt;count == 0) ; # if mesg is not defined nothing will print.
     return;
   }
   my $dn = $entry-&gt;dn; # Obtain DN of this entry
   @attrs = $entry-&gt;attributes; # Obtain attributes for this entry.
   foreach my $var (@attrs)
   {
    #get a list of values for a given attribute
    $attr = $entry-&gt;get_value( $var, asref =&gt; 1 );
    if ( defined($attr) )
    {
      foreach my $value ( @$attr )
      {
        print &quot;$var: $value\n&quot;;  # Print each value for the attribute.
      }
    }
   }
   #
   # For large search requests the following line of code
   # may be very important, it will reduce the amount of memory
   # used by the search results.
   #
   # If the user is not worried about memory usage then the line
   # of code can be omitted.
   #
   $mesg-&gt;pop_entry;
 }  # End of callback subroutine
</pre>
<p>As you can see the example is straightforward and it does not waste time waiting for all of the entries to be returned. However if the pop_entry method is not used the callback approach can allocate a lot of memory to the search request.</p> <h2>USING NET::LDAPS</h2> <h3>Using an SSL network connection, how do I connect to my server?</h3>
<p>This class is a subclass of Net::LDAP so all the normal Net::LDAP methods can be used with a Net::LDAPS object; see the documentation for Net::LDAP to find out how to query a directory server using the LDAP protocol.</p>
<p>The connection to the server is created when you create a new Net::LDAPS object, e.g.</p>

<pre>  $ldaps = Net::LDAPS-&gt;new($server,
                           port =&gt; '10000',
                           verify =&gt; 'require',
                           capath =&gt; '/usr/local/cacerts/',
                           );
</pre>
<p>Starting with version 0.28 perl-ldap also supports URIs in the new method. So, the above can also be expressed as:</p>

<pre>  $ldaps = Net::LDAP-&gt;new(&quot;ldaps://$server&quot;,
                           port =&gt; '10000',
                           verify =&gt; 'require',
                           capath =&gt; '/usr/local/cacerts/',
                           );
</pre>
<p>There are additional options to the new method with LDAPS URIs and the LDAPS new method and several additional methods are included in the LDAPS object class.</p>
<p>For further information and code examples read the LDAPS module documentation; perldoc Net::LDAPS</p> <h2>USING LDAP GROUPS.</h2> <h3>What are LDAP groups?</h3>
<p>LDAP groups are object classes that contain an attribute that can store multiple DN values. Two standard object classes are 'groupOfNames' (which has a 'member' attribute) and 'groupOfUniqueNames' (which has a 'uniqueMember' attribute.)</p>
<p>According to the RFCs a group can be a member of another group, but some LDAP server vendors restrict this flexibility by not allowing nested groups in their servers.</p>
<p>Two scripts for working with groups are available in the contrib directory. They are isMember.pl and printMembers.pl.</p> <h3>How do you format a filter to search for entries whose 'member' attribute has a particular value?</h3>
<p>Asking for (member=*) is OK - the directory uses the equality matching rule which is defined for the member attribute.</p>
<p>Asking for (member=c*) is not OK - there is no defined substring matching rule for the member attribute. That's because the member values are *not* strings, but distinguished names. There is no substring matching rule for DNs, see RFC 4519 section 2.7.</p>
<p>What you have to do is get the results of (member=*) and then select the required results from the returned values. You need to do this using knowledge of the string representation of DNs defined in RFC 4514, which is important because the same DN can have different string representations. So you need to perform some canonicalization if you want to be correct.</p> <h2>USING DSML.</h2> <h3>How can I access DSML features from perl-ldap?</h3>
<p>Directory Service Markup Language (DSML) is the XML standard for representing directory service information in XML.</p>
<p>Support for DSML is included in perl-ldap starting with version .20.</p>
<p>At the moment this module only reads and writes DSML entry entities. It cannot process any schema entities because schema entities are processed differently than elements.</p>
<p>Eventually this module will be a full level 2 consumer and producer enabling you to give you full DSML conformance.</p>
<p>The specification for DSML is at http://www.oasis-open.org/specs/</p>
<p>For further information and code examples read the DSML module documentation; perldoc Net::LDAP::DSML</p> <h2>USING CONTROLS AND VIRTUAL LISTS.</h2> <h3>How do I access the Control features?</h3>
<p>Support for LDAP version 3 Control objects is included in perl-ldap starting with version .20.</p>
<p>For further information and code examples read the Control module documentation; perldoc Net::LDAP::Control</p> <h3>How do I access the Virtual List features?</h3>
<p>Support for Virtual Lists is included in perl-ldap starting with version .20.</p>
<p>For further information and code examples read the Control module documentation; perldoc Net::LDAP::Control</p> <h2>GENERAL QUESTIONS.</h2> <h3>Are there any other code examples.</h3>
<p>Yes, there is an Examples pod file. To view the pod do the following command; perldoc Net::LDAP::Examples</p>
<p>There is user contributed software in the contrib directory that is supplied with the perl-ldap distribution. This is an excellent source of information on how to use the perl-ldap module.</p> <h3>Are there any performance issues with perl-ldap?</h3>
<p>In the vast majority of use cases (one user has suggested 9 out of 10) there are no performance issues with perl-ldap.</p>
<p>Where you may wish to use perl-ldap to perform, for example, a very large number of queries (e.g. 10,000) in succession you may find a noticeable performance difference between perl-ldap and non pure-Perl modules. This is not because of perl-ldap itself but because of the pure-Perl Convert::ASN1 module that it depends on.</p>
<p>You should make up your own mind, based upon your own situation (performance requirements, hardware etc.) as to whether you should use perl-ldap or not. The figures quoted in this answer are only indicative, and will differ for different people.</p> <h3>Can I contribute Perl scripts that use perl-ldap to the contrib section?</h3>
<p>Any one can submit a Perl script that uses perl-ldap for inclusion in the contrib section. The perl-ldap maintainers will determiner if the script will be included and will do the initial check in of the script to the Git repository at https://github.com/perl-ldap/perl-ldap.</p>
<p>There are a couple of requirements for consideration.</p>
<p>You must supply a one line description of your script to be included in the contrib README file.</p>
<p>Inside the script will be the pod documentation for the script. No auxiliary documentation will be allowed. For examples of how to do this see the tklkup script currently in the contrib section.</p> <h3>Is it possible to get a complete entry, DN and attributes without specifying the attributes name?</h3>
<p>Yes, just specify you want a list of no attributes back. The RFC says that this tells the server to return all readable attributes back (there may be access controls to prevent some from being returned.)</p>
<p>So in the search method, just set (for LDAPv2):</p>

<pre>                attrs =&gt; [ ]
</pre>
<p>If you are using LDAPv3, you can specify an attribute called &quot;*&quot; instead, which lets you ask for additional (i.g. operational) attributes in the same search.</p>

<pre>                attrs =&gt; [ &quot;*&quot; ]
</pre>
<p>To get all operational attributes in a search, some servers allow the use of the &quot;+&quot; pseudo attribute. So that with these servers</p>

<pre>                attrs =&gt; [ &quot;*&quot;, &quot;+&quot; ]
</pre>
<p>will return the most information from the server.</p> <h3>How do I put a JPEG photo into a entry in the directory?</h3>
<p>Follow the following code example, replacing the (...) with whatever is relevant to your setup.</p>

<pre>  use Net::LDAP;
  use Net::LDAP::Util qw(ldap_error_text);
  use CGI;
  local $/ = undef;
  my $jpeg = &lt;$filename&gt;;
  my $ldap = Net::LDAP-&gt;new(...);
  my $res = $ldap-&gt;bind(...);
     $res = $ldap-&gt;modify(...,
                   add =&gt; [ 'jpegPhoto' =&gt; [ $jpeg ] ]);
     $res = $ldap-&gt;unbind();
</pre> <h3>How do I add a jpeg photo into a entry in the directory via html-forms?</h3>
<p>Follow the following code example, replacing the (...) with whatever is relevant to your setup.</p>

<pre>  use Net::LDAP;
  use Net::LDAP::Util qw(ldap_error_text);
  use CGI;
  my $q = new CGI;
  print $q-&gt;header;
  print $q-&gt;start_html(-title =&gt; 'Change JPEG photo');
  if ($q-&gt;param('Update')) {
          my $filename = $q-&gt;param('jpeg');
          local $/ = undef;
          my $jpeg = &lt;$filename&gt;;
          my $ldap = Net::LDAP-&gt;new(...);
          my $res = $ldap-&gt;bind(...);
          $res = $ldap-&gt;modify(...,
                          add =&gt; [ 'jpegPhoto' =&gt; [ $jpeg ] ]);
          $res = $ldap-&gt;unbind();
  } else {
          print $q-&gt;start_multipart_form();
          print $q-&gt;filefield(-name =&gt; 'jpeg', -size =&gt; 50);
          print $q-&gt;submit('Update');
          print $q-&gt;end_form();
  }
  print $q-&gt;end_html();
</pre> <h3>What happens when you delete an attribute that does not exist?</h3>
<p>It is an error to delete an attribute that doesn't exist. When you get the error back the server ignores the entire modify operation you sent it, so you need to make sure the error doesn't happen.</p>
<p>Another approach, if you are using LDAPv3 (note beginning with version .27 Net::LDAP uses LDAPv3 by default) is to use a 'replace' with your attribute name and no values. In LDAPv3, this is defined to always work even if that attribute doesn't exist in the entry.</p>
<p>I.e.:</p>

<pre>  my $mesg = $ldap-&gt;modify( $entry, replace =&gt; { %qv_del_arry } );
</pre>
<p>But make sure you are using LDAPv3, because that is defined to <b>not</b> work in LDAPv2. (A nice incompatibility between LDAPv2 and LDAPv3.)</p> <h3>How can I delete a referral from an LDAP tree?</h3>
<p>Since this is a proprietary feature, you will have to check your server's documentation. You might find that you need to use a control. If there is a control called something like ManageDsaIT, that's the one you should probably use. For proper operation you will need the oid number for ManageDsaIT; 2.16.840.1.113730.3.4.2 and do not specify a value for type.</p>
<p>The code required will look similar to the following code snippet.</p>

<pre>  $mesg =  $ldap-&gt;delete(&quot;ref=\&quot;ldap://acme/c=us,o=bricks\&quot;,o=clay&quot;,
                  control =&gt; {type =&gt; &quot;2.16.840.1.113730.3.4.2&quot;} );
</pre> <h3>How do I add an ACI/ACL entry to a directory server with perl-ldap?</h3>
<p>ACIs and ACLs are proprietary features in LDAP. The following code snippet works with a Netscape directory server. You will need the specify the correct DN (-DN-) and correct attribute(s) (-ATTRNAMEs-).</p>

<pre>  my $aci = '(target=&quot;ldap:///-DN-&quot;)(targetattr=&quot;-ATTRNAMEs-&quot;)(version 3.0;
              acl &quot;-ACLNAME-&quot;; deny(all) userdn = &quot;ldap:///self&quot;;)' ;
  $ldap-&gt;modify($dn_modif, add =&gt; {'aci' =&gt; $aci });
</pre> <h3>How do I avoid file type and data type mis-matching when loading data from a Win32 system?</h3>
<p>When loading a binary attribute with data read from a file on a Win32 system, it has been noted that you should set &quot;binmode&quot; on the file before reading the file contents into the data array.</p>
<p>Another possible solution to this problem is to convert the binary data into a base64 encoded string and then store the encoded string in the file. Then when reading the file, decode the base64 encoded string back to binary and then use perl-ldap to store the data in the directory.</p> <h3>How do I create an account in Active Directory?</h3>
<p>Active Directory accounts need some AD-specific attributes (only the method we're interested in, no error checking):</p>

<pre>  $mesg = $ldap-&gt;add( 'cn=John Doe,cn=Users,dc=your,dc=ads,dc=domain',
                      attrs =&gt; [
                        objectClass =&gt; [ qw/top user/ ],
                        cn =&gt; 'John Doe',
                        sn =&gt; 'Doe',
                        givenName =&gt; 'John',
                        displayName =&gt; 'John &quot;the one&quot; Doe',
                        userAccountControl =&gt; 514,      # disabled regular user
                        sAMAccountName =&gt; 'JohnDoe',
                        userPrincipalName =&gt; 'JohnDoe@your.ads.domain'
                      ]
                    );
</pre>
<p>In order to find out what other attributes can be set, interactively edit the user in the Active Directory Users and Computers MCC plugin, perform an LDAP search operation to find out what changed, and update your &quot;add&quot; routine accordingly.</p> <h3>How can I create a group in Active Directory?</h3>
<p>Similar to accounts, groups need some AD-specific attributes too:</p>

<pre>  $mesg = $ldap-&gt;add( 'cn=NewGroup,cn=Users,dc=your,dc=ads,dc=domain',
                      attrs =&gt; [
                        objectClass =&gt; [ qw/top group/ ],
                        cn =&gt; 'NewGroup',
                        sAMAccountName =&gt; 'NewGroup',
                        groupType =&gt; 0x80000002         # global, security enabled group
                      ]
                    );
</pre> <h3>How do I search for disabled accounts in Active Directory</h3>
<p>The bit values in &quot;userAccountControl&quot; require the LDAP_MATCHING_RULE_BIT_AND matching rule's OID to be used in an extensible filter term:</p>

<pre>  $mesg = $ldap-&gt;search( base   =&gt; 'cn=Users,dc=your,dc=ads,dc=domain',
                         filter =&gt; '(&amp;(objectclass=user)' .
                                      (userAccountControl:1.2.840.113556.1.4.803:=2))',
                         attrs  =&gt; [ '1.1' ]
                       );
</pre> <h3>How can I search for security groups in Active Directory</h3>
<p>With groups, the same applies to the &quot;groupType&quot; bit-field:</p>

<pre>  $mesg = $ldap-&gt;search( base   =&gt; 'cn=Users,dc=your,dc=ads,dc=domain',
                         filter =&gt; '(&amp;(objectclass=group)' .
                                      (groupType:1.2.840.113556.1.4.803:=2147483648))',
                                      # 2147483648 = 0x80000000
                         attrs  =&gt; [ '1.1' ]
                       );
</pre> <h3>How can I search for all members of a group in AD (including group nesting)?</h3>
<p>AD allows you to find all members of a specified group, the direct members plus those that are member of the group via group nesting.</p>
<p>The trick to this is the special &quot;LDAP_MATCHING_RULE_IN_CHAIN&quot; matching rule:</p>

<pre>  $mesg = $ldap-&gt;search( base   =&gt; 'cn=Users,dc=your,dc=ads,dc=domain',
                         filter =&gt; '(memberOf:1.2.840.113556.1.4.1941:=cn=Testgroup,dc=your,dc=ads,dc=domain)',
                         attrs  =&gt; [ '1.1' ]
                       );
</pre> <h3>How can I search for all groups one user is a member of in AD (including group nesting)?</h3>
<p>Similarly you can search for all the groups one user is member of, either directly or via group nesting.</p>

<pre>  $mesg = $ldap-&gt;search( base   =&gt; 'dc=your,dc=ads,dc=domain',
                         filter =&gt; '(member:1.2.840.113556.1.4.1941:=cn=TestUser,ou=Users,dc=your,dc=ads,dc=domain)',
                         attrs  =&gt; [ '1.1' ]
                       );
</pre> <h3>How do I search for all members of a large group in AD?</h3>
<p>AD normally restricts the number of attribute values returned in one query. The exact number depends on the AD server version: it was ~1000 in Win2000, 1500 in Win2003 and is 5000 in Win2008 &amp; Win2008R2.</p>
<p>Performing the same standard search again will yield the same values again.</p>
<p>So, how can you get all members of a really large AD group?</p>
<p>The trick to use here is to use Microsoft's <i>range option</i> when searching, i.e instead of doing one search for plain &quot;member&quot;, perform multiple searches for e.g. &quot;member;range=1000-*&quot; where the range starting index increases accordingly:</p>

<pre>  my $mesg;
  my @members;
  my $index = 0;
  while ($index ne '*') {
    $mesg = $ldap-&gt;search( base   =&gt; 'cn=Testgroup,dc=your,dc=ads,dc=domain',
                           filter =&gt; '(objectclass=group)',
                           scope  =&gt; 'base',
                           attrs  =&gt; [ ($index &gt; 0) ? &quot;member;range=$index-*&quot; : 'member' ]
                         );
    if ($mesg-&gt;code == LDAP_SUCCESS) {
      my $entry = $mesg-&gt;entry(0);
      my $attr;
      # large group: let's do the range option dance
      if (($attr) = grep(/^member;range=/, $entry-&gt;attributes)) {
        push(@members, $entry-&gt;get_value($attr));
        if ($attr =~ /^member;range=\d+-(.*)$/) {
          $index = $1;
          $index++  if ($index ne '*');
        }
      }
      # small group: no need for the range dance
      else {
        @members = $entry-&gt;get_value('member');
        last;
      }
    }
    # failure
    else {
      last;
    }
  }
  if ($mesg-&gt;code == LDAP_SUCCESS) {
    # success: @members contains the members of the group
  }
  else {
    # failure: deal with the error in $mesg
  }
</pre>
<p>See &lt;http://msdn.microsoft.com/en-us/library/windows/desktop/aa367017.aspx&gt; for more details.</p> <h3>How do I create a Microsoft Exchange 5.x user?</h3>
<p>This is a solution provided by a perl-ldap user.</p>
<p>This code works with ActiveState Perl running on WinNT 4. Please note that this requires the Win32::Perms module, and needs valid NT account info to replace the placeholders.</p>

<pre>  use Net::LDAP;
  use Net::LDAP::Util;
  use Win32::Perms;
  #Constants taken from ADSI Type Library
  $ADS_RIGHT_EXCH_ADD_CHILD = 1;
  $ADS_RIGHT_EXCH_DELETE = 0x10000;
  $ADS_RIGHT_EXCH_DS_REPLICATION = 64;
  $ADS_RIGHT_EXCH_DS_SEARCH = 256;
  $ADS_RIGHT_EXCH_MAIL_ADMIN_AS = 32;
  $ADS_RIGHT_EXCH_MAIL_RECEIVE_AS = 16;
  $ADS_RIGHT_EXCH_MAIL_SEND_AS = 8;
  $ADS_RIGHT_EXCH_MODIFY_ADMIN_ATT = 4;
  $ADS_RIGHT_EXCH_MODIFY_SEC_ATT = 128;
  $ADS_RIGHT_EXCH_MODIFY_USER_ATT = 2;
  $EXCH_USER_RIGHTS = $ADS_RIGHT_EXCH_MAIL_RECEIVE_AS |
  $ADS_RIGHT_EXCH_MAIL_SEND_AS |
  $ADS_RIGHT_EXCH_MODIFY_USER_ATT;
  $exch = Net::LDAP-&gt;new('server', debug =&gt;0) || die $@;
  $exch-&gt;bind( 'cn=admin_user,cn=nt_domain,cn=admin', version =&gt;3,
  password=&gt;'password');
  $myObj = Win32::Perms-&gt;new();
  $Result = $myObj-&gt;Owner('nt_domain\user_name');
  $myObj-&gt;Group('nt_domain\Everyone');
  $myObj-&gt;Allow('nt_domain\user_name',
  $EXCH_USER_RIGHTS,OBJECT_INHERIT_ACE);
  $BinarySD = $myObj-&gt;GetSD(SD_RELATIVE);
  $TextSD = uc(unpack( &quot;H*&quot;, $BinarySD ));
  Win32::Perms::ResolveSid('nt_domain\user_name', $sid);
  $mysid = uc(unpack(&quot;H*&quot;,$sid));
  $result = $exch-&gt;add ( dn   =&gt;
                'cn=user_name,cn=container,ou=site,o=organisation',
                attr =&gt; [ 'objectClass' =&gt; ['organizationalPerson'],
                          'cn'   =&gt; 'directory_name',
                          'uid' =&gt; 'mail_nickname',
                          'mail' =&gt; 'smtp_address',
                        'assoc-nt-account' =&gt; [ $mysid ],
                        'nt-security-descriptor' =&gt; [ $TextSD ],
                        'mailPreferenceOption'  =&gt; 0
                        ]
              );
  print ldap_error_name($result-&gt;code);
</pre> <h3>How do I reset a user's password ...</h3>
<p><i>... in most LDAP servers?</i></p>
<p>Most LDAP servers use the standard userPassword attribute as the attribute to set when you want to change a user's password.</p>
<p>They usually allow one to set the password either using the regular modify operation on the userPassword attribute or using the extended LDAP Password Modify operation defined in RFC3062.</p>
<p>The recommended method is the extended Password Modify operation, which offers a standardized way to set user passwords but unfortunately is not available on all LDAP servers.</p>
<p>Whether the extended Password Modify operation is available can be found out by searching the attribute supportedExtension for the value 1.3.6.1.4.1.4203.1.11.1 in the RootDSE object.</p>
<p>If the extended Password Modify operation is not available the alternative is the regular modification of the userPassword attribute.</p>
<p>But this method has some drawbacks:</p>
<ul> <li>Depending on the type of the server the arguments to the modify operations may vary. Some want the modify done with replace, some want it done by explicitly deleting the old password and add of the new one. This may even depend on whether you change the password for the bound user or as an administrator for another user.</li> <li>With the modify operation some servers expect the client to do the hashing of the password on the client side. I.e. all clients that set passwords need to agree on the algorithm and the format of the hashed password.</li> <li>Some LDAP servers do not allow setting the password if the connection is not sufficiently secured. I.e. require SSL or TLS support to set the password (which is heavily recommended anyway ;-)</li>
</ul>
<p>Here is an example of how to change your own password (for brevity's sake error checking is left out):</p>

<pre>  use Net::LDAP;
  my $ldap = Net::LDAP-&gt;new('ldaps://server.domain')  or  die &quot;$@&quot;;
  my $mesg = $ldap-&gt;bind('cn=Joe User,dc=perl,dc=ldap,dc=org',
                         password =&gt; 'oldPW');
  my $rootdse = $ldap-&gt;root_dse();
  if ($rootdse-&gt;supported_extension('1.3.6.1.4.1.4203.1.11.1')) {
      require Net::LDAP::Extension::SetPassword;
      $mesg = $ldap-&gt;set_password(user =&gt; 'cn=Joe User,dc=perl,dc=ldap,dc=org',
                                  oldpasswd =&gt; 'oldPW',
                                  newpasswd =&gt; 'newPW');
  }
  else {
      $mesg = $ldap-&gt;modify('cn=Joe User,dc=perl,dc=ldap,dc=org',
                            changes =&gt; [
                                delete =&gt; [ userPassword =&gt; $oldPW ]
                                add    =&gt; [ userPassword =&gt; $newPW ] ]);
  }
  $ldap-&gt;unbind();
</pre>
<p><i>... in MS Active Directory?</i></p>
<p>With Active Directory a user's password is stored in the unicodePwd attribute and changed using the regular modify operation.</p>
<p>ADS expects this password to be encoded in Unicode - UTF-16 to be exact. Before the Unicode conversion is done the password needs to be surrounded by double quotes which do not belong to the user's password.</p>
<p>For the password modify operation to succeed SSL is required.</p>
<p>When changing the password for the user bound to the directory ADS expects it to be done by deleting the old password and adding the new one. When doing it as a user with administrative privileges replacing the unicodePwd's value with a new one is allowed too.</p>
<p>Perl-ldap contains convenience methods for Active Directory that allow one to perform this task very easily.</p>
<p>Here's an example that demonstrates setting your own password from $oldPW to $newPW (again almost no error checking):</p>

<pre>  use Net::LDAP;
  use Net::LDAP::Extra qw(AD);
  my $ldap = Net::LDAP-&gt;new('ldaps://ads.domain.controller')  or  die &quot;$@&quot;;
  my $mesg = $ldap-&gt;bind('cn=Joe User,dc=your,dc=ads,dc=domain',
                         password =&gt; $oldPW);
  $mesg = $ldap-&gt;change_ADpassword('cn=Joe User,dc=your,dc=ads,dc=domain',
                                   $oldPW, $newPW);
  $ldap-&gt;unbind();
</pre>
<p>And the same for perl-ldap versions before 0.49, where everything needs to be done by hand:</p>

<pre>  use Net::LDAP;
  use Unicode::Map8;
  use Unicode::String qw(utf16);
  # build the conversion map from your local character set to Unicode
  my $charmap = Unicode::Map8-&gt;new('latin1')  or  die;
  # surround the PW with double quotes and convert it to UTF-16
  # byteswap() was necessary in experiments on i386 Linux, YMMV
  my $oldUniPW = $charmap-&gt;tou('&quot;'.$oldPW.'&quot;')-&gt;byteswap()-&gt;utf16();
  my $newUniPW = $charmap-&gt;tou('&quot;'.$newPW.'&quot;')-&gt;byteswap()-&gt;utf16();
  my $ldap = Net::LDAP-&gt;new('ldaps://ads.domain.controller')  or  die &quot;$@&quot;;
  my $mesg = $ldap-&gt;bind('cn=Joe User,dc=your,dc=ads,dc=domain',
                         password =&gt; $oldPW);
  $mesg = $ldap-&gt;modify('cn=Joe User,dc=your,dc=ads,dc=domain',
                        changes =&gt; [
                            delete =&gt; [ unicodePwd =&gt; $oldUniPW ]
                            add    =&gt; [ unicodePwd =&gt; $newUniPW ] ]);
  $ldap-&gt;unbind();
</pre> <h3>How can I simulate server failover?</h3>
<p>Perl-ldap does not do server failover, however there are several programming options for getting around this situation.</p>
<p>Here is one possible solution:</p>

<pre>  $ldaps = Net::LDAPS-&gt;new([ $ldapserverone, $ldapservertwo ],
                           port=&gt;636, timeout=&gt;5)  or  die &quot;$@&quot;;
</pre>
<p>For perl-ldap versions before 0.27, the same goal can be achieved using:</p>

<pre>  unless ( $ldaps =
            Net::LDAPS-&gt;new($ldapserverone,
                            port=&gt;636,timeout=&gt;5) )
          {
              $ldaps = Net::LDAPS-&gt;new($ldapservertwo,
                                       port=&gt;636,timeout=&gt;20) ||
              return
              &quot;Can't connect to $ldapserverone or $ldapservertwo via LDAPS: $@&quot;;
          }
</pre> <h2>Using X.509 certificates.</h2> <h3>How do I store X.509 certificates in the directory?</h3>
<p>The first problem here is that there are many different formats to hold certificates in, for example PEM, DER, PKCS#7 and PKCS#12. The directory <b>only</b> uses the DER format (more correctly, it only uses the BER format) which is a binary format.</p>
<p>Your first job is to ensure that your certificates are therefore in DER/BER format. You could use OpenSSL to convert from PEM like this:</p>

<pre>  openssl x509 -inform PEM -in cert.pem -outform DER -out cert.der
</pre>
<p>Consult the OpenSSL documentation to find out how to perform other conversions.</p>
<p>To add a certificate to the directory, just slurp in the DER/BER certificate into a scalar variable, and add it to the entry's userCertificate attribute. How you do that will depend on which version of LDAP you are using.</p>
<p>To slurp in the certificate try something like this:</p>

<pre>  my $cert;
  {
      local $/ = undef; # Slurp mode
      open CERT, &quot;cert.der&quot; or die;
      binmode CERT;     # for Windows e.a.
      $cert = &lt;CERT&gt;;
      close CERT;
  }
  # The certificate is now in $cert
</pre>
<p>For LDAPv2, because most directory vendors ignore the string representation of certificates defined in RFC 1778, you should add this value to the directory like this:</p>

<pre>  $res = $ldap-&gt;modify(&quot;cn=My User, o=My Company,c=XY&quot;,
                       add =&gt; [
                               'userCertificate' =&gt; [ $cert ]
                              ]);
  die &quot;Modify failed (&quot; . ldap_error_name($res-&gt;code) . &quot;)\n&quot;
      if $res-&gt;code;
</pre>
<p>For LDAPv3, you must do this instead:</p>

<pre>  $res = $ldap-&gt;modify(&quot;cn=My User, o=My Company, c=XY&quot;,
                       add =&gt; [
                               'userCertificate;binary' =&gt; [ $cert ]
                              ]);
  die &quot;Modify failed (&quot; . ldap_error_name($res-&gt;code) . &quot;)\n&quot;
      if $res-&gt;code;
</pre>
<p>Of course, the entry you are trying to add the certificate to must use object classes that permit the userCertificate attribute, otherwise the modify will fail with an object class violation error. The inetOrgPerson structural object class permits userCertificates, as does the strongAuthenticationUser auxiliary object class. Others might also.</p> <h3>How do I search objects by the contents of certificates.</h3>
<p>The directory needs to support one or more of the certificate*Match matching rules.</p>
<p>Then using the filter (for certificateExactMatch)</p>

<pre>  (userCertificate={ serialNumber 1234, issuer &quot;cn=CA,o=TrustCenter&quot; })
</pre>
<p>allows searching for the objects containing the attribute userCertificate with a certificate matching these criteria.</p>
<p>Please note that the exact syntax of the values for the serialNumber and the issuer above may depend on the LDAP server. In any case the example above works with OpenLDAP 2.4.33.</p> <h2>ADDITIONAL DIRECTORY AND LDAP RESOURCES.</h2> <h3>URLs.</h3>
<p>Net::LDAP::Server - LDAP server framework in Perl http://search.cpan.org/search?module=Net::LDAP::Server https://github.com/alexrj/Net-LDAP-Server</p>
<p>Net::LDAP::SimpleServer - LDAP server in Perl http://search.cpan.org/search?module=Net::LDAP::SimpleServer https://github.com/russoz/Net-LDAP-SimpleServer</p>
<p>LemonLDAP::NG - Web SingleSignOn solution &amp; SAML IdP in Perl http://lemonldap-ng.org/</p>
<p>Dancer::Plugin::LDAP - LDAP plugin for Dancer micro framework http://search.cpan.org/search?module=Dancer::Plugin::LDAP https://github.com/racke/Dancer-Plugin-LDAP</p>
<p>Directory Services Mark Language (DSML) http://www.oasis-open.org/specs/</p>
<p>eMailman LDAP information http://www.emailman.com/ldap/</p>
<p>Rafael Corvalan's LDAP shell http://sf.net/projects/ldapsh</p>
<p>Jeff Hodges's Kings Mountain LDAP http://www.kingsmountain.com/ldapRoadmap.shtml (outdated: last update was in 2004)</p>
<p>willeke.com's LDAP Wiki http://ldapwiki.willeke.com/wiki/LDAP</p>
<p>OpenLDAP Directory Server - open source LDAP server. http://www.openldap.org/</p>
<p>389 Directory Server - open source LDAP server http://port389.org/</p>
<p>ApacheDS - open source LDAP server in Java http://directory.apache.org/</p>
<p>CriticalPath http://www.cp.net/</p>
<p>ForgeRock's OpenDS - LDAPv3 server with additional REST APIs http://www.forgerock.com/opendj.html</p>
<p>IBM Tivoli Directory Server http://www-01.ibm.com/software/tivoli/products/directory-server/</p>
<p>Isode (was MessagingDirect) http://www.isode.com/</p>
<p>Nexor's X.500 and Internet Directories http://www.nexor.com/info/directory.htm/</p>
<p>Novell's eDirectory http://www.novell.com/</p>
<p>Octet String http://www.octetstring.com/</p>
<p>SUN JAVA JNDI (Java Naming and Directory Interface) http://java.sun.com/products/jndi/overview.html</p>
<p>Oracle Directory Server Enterprise Edition, formerly Sun One, formerly iPlanet. http://www.oracle.com/technetwork/middleware/id-mgmt/index-085178.html</p>
<p>OptimalIDM - Virtual Identity Server - .NET LDAP virtual directory http://www.optimalidm.com/products/vis/Virtual-Directory-Server-VDS.aspx</p>
<p>Quest One Quick Connect Virtual Directory Server - LDAP virtual directory http://www.quest.com/quest-one-quick-connect-virtual-directory-server/</p>
<p>UnboundID's Identity data platform https://www.unboundid.com/</p>
<p>Virtual Directory Blogger https://virtualdirectory.wordpress.com/</p>
<p>eldapo - a directory manager's blog http://eldapo.blogspot.de/</p>
<p>Eine deutsche LDAP Website A German LDAP Website http://verzeichnisdienst.de/ldap/Perl/index.html</p>
<p>(non-exhaustive) list of LDAP software on Wikipedia http://en.wikipedia.org/wiki/List_of_LDAP_software</p>
<p>&quot;RFC Sourcebook&quot; on LDAP http://www.networksorcery.com/enp/protocol/ldap.htm</p>
<p>web2ldap - WWW gateway to LDAP server in Python http://www.web2ldap.de/</p>
<p>Softerra LDAP Browser / Administrator http://www.ldapbrowser.com/</p>
<p>The 2 following URLs deal mainly with Microsoft's Active Directory.</p>
<p>Directory Works http://directoryworks.com/</p>
<p>LDAP Client .Net &amp; ActiveX LDAP Client http://www.ldapservices.com/Products/Default.aspx</p> <h3>BOOKS</h3>
<p>Developing LDAP and ADSI Clients for Microsoft(R) Exchange. By Sven B. Schreiber. ISBN: 0201657775</p>
<p>Implementing LDAP. By Mark Wilcox. ISBN: 1861002211</p>
<p>LDAP: Programming Directory-Enabled Applications With Lightweight Directory Access Protocol. By Tim Howes, Mark Smith. ISBN: 1578700000</p>
<p>LDAP Programming; Directory Management and Integration. By Clayton Donley. ISBN: 1884777910</p>
<p>LDAP Programming with Java. By Rob Weltman, Tony Dahbura. ISBN: 0201657589</p>
<p>LDAP System Administration. By Gerald Carter. ISBN: 1565924916</p>
<p>Managing Enterprise Active Directory Services. By Robbie Allen, Richard Puckett. ISBN: 0672321254</p>
<p>Solaris and LDAP Naming Services. By Tom Bialaski, Michael Haines. ISBN: 0-13-030678-9</p>
<p>Understanding and Deploying LDAP Directory Services (2ed). By Tim Howes, Mark Smith, Gordon Good. ISBN: 0672323168</p>
<p>LDAP Directories Explained. By Brian Arkills. ISBN 0-201-78792-X</p> <h2>AUTHORS</h2>
<p>Any good FAQ is made up of many authors, everyone that contributes information to the perl-ldap mail list is a potential author.</p>
<p>An attempt to maintain this FAQ is being done by Chris Ridd &lt;chris.ridd@isode.com&gt; and Peter Marschall &lt;peter@adpm.de&gt;. It was previously updated by Clif Harden &lt;charden@pobox.com&gt;.</p>
<p>The original author of this FAQ was Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Graham Barr, (c) 2012 Peter Marschall. All rights reserved. This document is distributed, and may be redistributed, under the same terms as Perl itself.</p>
