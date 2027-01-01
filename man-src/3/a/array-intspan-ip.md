---
title: "Array::IntSpan::IP(3)"
name: "array-intspan-ip"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-intspan-ip/"
description: "Array::IntSpan::IP – a Module for arrays using IP addresses as indices"
---

<p>Array::IntSpan::IP – a Module for arrays using IP addresses as indices</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::IntSpan::IP;
  my $foo = Array::IntSpan::IP-&gt;new(['123.45.67.0',   '123.45.67.255', 'Network 1'],
                                    ['123.45.68.0',   '123.45.68.127', 'Network 2'],
                                    ['123.45.68.128', '123.45.68.255', 'Network 3']);
  print "The address 123.45.68.37 is on network ".$foo-&gt;lookup("\173\105\150\45").".\n";
  unless (defined($foo-&gt;lookup(((123*256+45)*256+65)*256+67))) {
    print "The address 123.45.65.67 is not on a known network.\n";
  }
  print "The address 123.45.68.177 is on network ".$foo-&gt;lookup("123.45.68.177").".\n";
  $foo-&gt;set_range('123.45.68.128', '123.45.68.255', 'Network 4');
  print "The address 123.45.68.177 is now on network ".$foo-&gt;lookup("123.45.68.177").".\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Array::IntSpan::IP&quot; brings the advantages of &quot;Array::IntSpan&quot; to IP address indices. Anywhere you use an index in &quot;Array::IntSpan&quot;, you can use an IP address in one of three forms in &quot;Array::IntSpan::IP&quot;. The three accepted forms are:</p>
<dl> 
<dt>Dotted decimal</dt> 
<dd>This is the standard human-readable format for IP addresses. The conversion checks that the octets are in the range 0-255. Example: '123.45.67.89'.</dd> 
<dt>Network string</dt> 
<dd>A four character string representing the octets in network order. Example: &quot;\173\105\150\131&quot;.</dd> 
<dt>Integer</dt> 
<dd>A integer value representing the IP address. Example: &quot;((123*256+45)*256+67)*256+89&quot; or 2066563929.</dd>
</dl>
<p>Note that the algorithm has no way of distinguishing between the integer values 1000 through 9999 and the network string format. It will presume network string format in these instances. For instance, the integer 1234 (representing the address '0.0.4.210') will be interpreted as &quot;\61\62\63\64&quot;, or the IP address '49.50.51.52'. This is unavoidable since Perl does not strongly type integers and strings separately and there is no other information available to distinguish between the two in this situation. I do not expect that this will be a problem in most situations. Most users will probably use dotted decimal or network string notations, and even if they do use the integer notation the likelihood that they will be using the addresses '0.0.3.232' through '0.0.39.15' as indices is relatively low.</p> <h2>METHODS</h2> <h3>ip_as_int</h3>
<p>The class method &quot;Array::IntSpan::IP::ip_as_int&quot; takes as its one parameter the IP address in one of the three formats mentioned above and returns the integer notation.</p> <h2>AUTHOR</h2>
<p>Toby Everett, teverett@alascom.att.com</p>
