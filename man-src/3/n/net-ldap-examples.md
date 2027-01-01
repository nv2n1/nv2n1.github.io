---
title: "Net::LDAP::Examples(3)"
name: "net-ldap-examples"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-examples/"
description: "Net::LDAP::Examples – PERL LDAP by Example"
---

<p>Net::LDAP::Examples – PERL LDAP by Example</p> <h2>DESCRIPTION</h2>
<p>The following examples are of course PERL code, found to work with the Net::LDAP modules.</p>
<p>The intent of this document is to give the reader a <i>cut and paste</i> jump start to getting an LDAP application working.</p>
<p>Below you will find snippets of code that should work as-is with only a small amount of work to correct any variable assignments and LDAP specifics, e.g. Distinguished Name Syntax, related to the user's own implementation.</p>
<p>The <i>S</i>tandard <i>O</i>perating <i>P</i>rocedure that is followed here is:</p>
<dl> 
<dt>1 Package		- use Net::LDAP</dt> 
 
<dt>2 Initialization	- new</dt> 
 
<dt>3 Binding		- bind</dt> 
 
<dt>4 Operation	- add modify moddn search</dt> 
 
<dt>4.1 Processing	- displaying data from a search</dt> 
 
<dt>5 Error		- displaying error information</dt> 
 
<dt>6 Unbinding	- unbind</dt> 

</dl>
<p>Look to each of these for a snippet of code to meet your needs.</p>
<p><b>What is not covered in these examples at this time:</b></p>
<dl> 
<dt><i>abandon</i> and <i>compare</i> methods</dt> 
 
<dt><i>callback</i> subroutines</dt> 

</dl> <h2>CODE</h2> <h3>PACKAGE - Definitions</h3>
<pre> use Net::LDAP;
</pre> <h3>INITIALIZING</h3>
<pre> $ldap = Net::LDAP-&gt;new ( &quot;yourLDAPhost.yourCompany.com&quot; ) or die &quot;$@&quot;;
</pre> <h3>BINDING</h3>
<pre> $mesg = $ldap-&gt;bind ( version =&gt; 3 );          # use for searches
 $mesg = $ldap-&gt;bind ( &quot;$userToAuthenticate&quot;,
                       password =&gt; &quot;$passwd&quot;,
                       version =&gt; 3 );          # use for changes/edits
 # see your LDAP administrator for information concerning the
 # user authentication setup at your site.
</pre> <h3>OPERATION - Generating a SEARCH</h3>
<pre> sub LDAPsearch
 {
   my ($ldap,$searchString,$attrs,$base) = @_;
   # if they don't pass a base... set it for them
   if (!$base ) { $base = &quot;o=mycompany, c=mycountry&quot;; }
   # if they don't pass an array of attributes...
   # set up something for them
   if (!$attrs ) { $attrs = [ 'cn','mail' ]; }
   my $result = $ldap-&gt;search ( base    =&gt; &quot;$base&quot;,
                                scope   =&gt; &quot;sub&quot;,
                                filter  =&gt; &quot;$searchString&quot;,
                                attrs   =&gt;  $attrs
                              );
</pre>
<p>}</p>

<pre> my @Attrs = ( );               # request all available attributes
                                # to be returned.
 my $result = LDAPsearch ( $ldap, &quot;sn=*&quot;, \@Attrs );
</pre> <h3>PROCESSING - Displaying SEARCH Results</h3>
<pre> #------------
 #
 # Accessing the data as if in a structure
 #  i.e. Using the &quot;as_struct&quot;  method
 #
 my $href = $result-&gt;as_struct;
 # get an array of the DN names
 my @arrayOfDNs  = keys %$href;        # use DN hashes
 # process each DN using it as a key
 foreach ( @arrayOfDNs ) {
   print $_, &quot;\n&quot;;
   my $valref = $$href{$_};
   # get an array of the attribute names
   # passed for this one DN.
   my @arrayOfAttrs = sort keys %$valref; #use Attr hashes
   my $attrName;
   foreach $attrName (@arrayOfAttrs) {
     # skip any binary data: yuck!
     next if ( $attrName =~ /;binary$/ );
     # get the attribute value (pointer) using the
     # attribute name as the hash
     my $attrVal =  @$valref{$attrName};
     print &quot;\t $attrName: @$attrVal \n&quot;;
   }
   print &quot;#-------------------------------\n&quot;;
   # End of that DN
 }
 #
 #  end of as_struct method
 #
 #--------
 #------------
 #
 # handle each of the results independently
 # ... i.e. using the walk through method
 #
 my @entries = $result-&gt;entries;
 my $entr;
 foreach $entr ( @entries ) {
   print &quot;DN: &quot;, $entr-&gt;dn, &quot;\n&quot;;
   my $attr;
   foreach $attr ( sort $entr-&gt;attributes ) {
     # skip binary we can't handle
     next if ( $attr =~ /;binary$/ );
     print &quot;  $attr : &quot;, $entr-&gt;get_value ( $attr ) ,&quot;\n&quot;;
   }
   print &quot;#-------------------------------\n&quot;;
 }
 #
 # end of walk through method
 #------------
</pre> <h3>OPERATION - Modifying entries</h3>
<pre> #
 #   Modify
 #
 #  for each of the modifies below you'll need to supply
 #  a full DN (Distinguished Name) for the $dn variable.
 #   example:
 #    cn=Jo User,ou=person,o=mycompany,c=mycountry
 #
 #   I would recommend doing a search (listed above)
 #   then use the dn returned to populate the $dn variable.
 #
 #  Do we only have one result returned from the search?
 if ( $result-&gt;count != 1 ) { exit; }  # Nope.. exit
 my $dn = $entries[0]-&gt;dn;         # yes.. get the DN
 #######################################
 #
 #   MODIFY using a HASH
 #
 my %ReplaceHash = ( keyword =&gt; &quot;x&quot;, proxy =&gt; &quot;x&quot; );
 my $result = LDAPmodifyUsingHash ( $ldap, $dn, \%ReplaceHash );
 sub LDAPmodifyUsingHash
 {
   my ($ldap, $dn, $whatToChange ) = @_;
   my $result = $ldap-&gt;modify ( $dn,
                                replace =&gt; { %$whatToChange }
                              );
   return $result;
 }
 #######################################
 #
 #   MODIFY using a ARRAY List
 #
 my @ReplaceArrayList = [ 'keyword', &quot;xxxxxxxxxx&quot;,
                          'proxy' , &quot;yyyyyyyyyy&quot;   ];
 my $result = LDAPmodifyUsingArrayList ( $ldap, $dn, \@ReplaceArrayList );
 sub LDAPmodifyUsingArrayList
 {
   my ($ldap, $dn, $whatToChange ) = @_;
   my $result = $ldap-&gt;modify ( $dn,
                                changes =&gt; [
                                  replace =&gt; @$whatToChange
                                ]
                              );
   return $result;
 }
 #######################################
 #
 #   MODIFY using a ARRAY
 #
 my @ReplaceArray = ( 'keyword', &quot;xxxxxxxxxx&quot; ,
                      'proxy' , &quot;yyyyyyyyyy&quot;   );
 my $result = LDAPmodifyUsingArray ( $ldap, $dn, \@ReplaceArray );
 sub LDAPmodifyUsingArray
 {
   my ($ldap, $dn, $whatToChange ) = @_;
   my $result = $ldap-&gt;modify ( $dn,
                                changes =&gt; [
                                  replace =&gt; [ @$whatToChange ]
                                ]
                              );
   return $result;
 }
 #######################################
 #
 #   MODIFY an existing record using 'Changes'
 #    (or combination of add/delete/replace)
 #
 my @whatToChange;
 my @ReplaceArray;
 my @DeleteArray;
 my @AddArray;
 push @AddArray, 'cn', &quot;me myself&quot;;
 push @ReplaceArray, 'sn', '!@#$%^&amp;*()__+Hello There';
 push @ReplaceArray, 'cn', &quot;me myself I&quot;;
 push @DeleteArray, 'cn', &quot;me myself&quot;;
 if ( $#ReplaceArray &gt; 0 ) {
   push @whatToChange, 'replace';
   push @whatToChange, \@ReplaceArray;
 }
 if ( $#DeleteArray &gt; 0 ) {
   push @whatToChange, 'delete';
   push @whatToChange, \@DeleteArray;
 }
 if ( $#AddArray &gt; 0 ) {
   push @whatToChange, 'add';
   push @whatToChange, \@AddArray;
 }
 $result = LDAPmodify ( $ldap, $dn, \@whatToChange );
 sub LDAPmodify
 {
   my ($ldap, $dn, $whatToChange) = @_;
   my $result = $ldap-&gt;modify ( $dn,
                                changes =&gt; [
                                  @$whatToChange
                                ]
                              );
   return $result;
 }
</pre> <h3>OPERATION - Changing the RDN</h3>
<pre> my $newRDN = &quot;cn=Joseph User&quot;;
 my $result = LDAPrdnChange ( $ldap, $dn, $newRDN, &quot;archive&quot; );
 sub LDAPrdnChange
 {
   my ($ldap,$dn,$whatToChange,$action) = @_;
   my $branch;
   #
   # if the archive action is selected, move this
   # entry to another place in the directory.
   #
   if ( $action =~ /archive/i )  {
     $branch = &quot;ou=newbranch, o=mycompany, c=mycountry&quot;;
   }
   #
   # use the 'deleteoldrdn' to keep from getting
   # multivalues in the NAMING attribute.
   # in most cases that would be the 'CN' attribute
   #
   my $result = $ldap-&gt;moddn ( $dn,
                               newrdn =&gt; $whatToChange,
                               deleteoldrdn =&gt; '1',
                               newsuperior =&gt; $branch
                             );
   return $result;
 }
</pre> <h3>OPERATION - Adding a new Record</h3>
<pre> my $DNbranch = &quot;ou=bailiwick, o=mycompany, c=mycountry&quot;;
 #
 # check with your Directory Schema or Administrator
 # for the correct objectClass... I'm sure it'll be different
 #
 my $CreateArray = [
   objectClass =&gt; [ &quot;top&quot;, &quot;person&quot;, &quot;organizationalPerson&quot;, &quot;inetOrgPerson&quot; ],
   cn =&gt; &quot;Jane User&quot;,
   uid =&gt; &quot;0000001&quot;,
   sn =&gt; &quot;User&quot;,
   mail =&gt; 'JaneUser@mycompany.com'
 ];
 #
 # create the  new DN to look like this
 # &quot; cn=Jo User + uid=0000001 , ou=bailiwick, o=mycompany, c=mycountry &quot;
 #
 # NOTE: this DN  MUST be changed to meet your implementation
 #
 my $NewDN = &quot;@$CreateArray[2]=&quot;.
             &quot;@$CreateArray[3]+&quot;.
             &quot;@$CreateArray[4]=&quot;.
             &quot;@$CreateArray[5],&quot;.
             $DNbranch;
 LDAPentryCreate($ldap, $NewDN, $CreateArray);
 #
 # CreateArray is a reference to an anonymous array
 # you have to dereference it in the  subroutine it's
 # passed to.
 #
 sub LDAPentryCreate
 {
    my ($ldap, $dn, $whatToCreate) = @_;
    my $result = $ldap-&gt;add ( $dn, attrs =&gt; [ @$whatToCreate ] );
    return $result;
 }
</pre> <h3>ERROR - Retrieving and Displaying ERROR information</h3>
<pre> if ( $result-&gt;code ) {
   #
   # if we've got an error... record it
   #
   LDAPerror ( &quot;Searching&quot;, $result );
 }
 sub LDAPerror
 {
   my ($from, $mesg) = @_;
   print &quot;Return code: &quot;, $mesg-&gt;code;
   print &quot;\tMessage: &quot;, $mesg-&gt;error_name;
   print &quot; :&quot;,          $mesg-&gt;error_text;
   print &quot;MessageID: &quot;, $mesg-&gt;mesg_id;
   print &quot;\tDN: &quot;, $mesg-&gt;dn;
   #---
   # Programmer note:
   #
   #  &quot;$mesg-&gt;error&quot; DOESN'T work!!!
   #
   #print &quot;\tMessage: &quot;, $mesg-&gt;error;
   #-----
 }
</pre> <h3>UNBIND</h3>
<pre> $ldap-&gt;unbind;
</pre> <h2>LDAP SCHEMA RETRIEVAL</h2>
<p>The following code snippet shows how to retrieve schema information.</p>
<p>The first procedure is to initialize a new LDAP object using the same procedures as listed at the beginning of this document.</p>
<p>The second procedure is to bind to your directory server. Some servers may require authentication to retrieve the schema from the directory server. This procedure is listed at the beginning of this document too.</p>
<p>After a successful bind you are ready to retrieve the schema information. You do this by initializing a schema object.</p>

<pre> $schema = $ldap-&gt;schema ( );
</pre>
<p>In this case Net::LDAP will attempt to determine the dn under which the schema can be found. First it will look for the attribute &quot;subschemaSubentry&quot; in the root DSE. If that cannot be found then it will default to the assumption of &quot;cn=schema&quot;</p>
<p>Alternatively you can specify the dn where the schema is to be found with</p>

<pre> $schema = $ldap-&gt;schema ( dn =&gt; $dn );
</pre>
<p>Once we have a dn to search for, Net::LDAP will fetch the schema entry with</p>

<pre>  $mesg = $self-&gt;search ( base   =&gt; $dn,
                          scope  =&gt; 'base',
                          filter =&gt; '(objectClass=subschema)',
                        );
</pre>
<p>Once the schema object has been initialized, schema methods are used to retrieve the data. There are a number of ways this can be done. Information on the schema methods can be found in the Net::LDAP::Schema pod documentation.</p>
<p>The following is a code snippet showing how to get and display information about returned attributes.</p>

<pre> #
 # Get the attributes
 #
 @attributes = $schema-&gt;all_attributes ( );
 #
 # Display the attributes
 #
 foreach $ar ( @attributes ) {
   print &quot;attributeType: &quot;, $ar-&gt;{name}, &quot;\n&quot;;
   #
   # Print all the details
   #
   foreach $key ( keys %{$ar} ) {
     print join ( &quot;\n\t\t&quot;, &quot;\t$key:&quot;,
                  ref ( $ar-&gt;{$key} ) ? @{$ar-&gt;{$key}} : $ar-&gt;{$key}
                ), &quot;\n&quot;;
   }
 }
</pre>
<p>The process is the basically the same for getting objectClass information. Where schema-&gt;<b>all_attributes()</b> is used, substitute schema-&gt;<b>all_objectclasses()</b>. From that point on the process is the same for both objectClasses and attributes.</p> <h2>BUGS</h2>
<p>None known, but there may be some</p> <h2>AUTHOR (of this document)</h2>
<p>Russell Biggs &lt;rgb@ticnet.com&gt;</p> <h2>COPYRIGHT</h2>
<p>All rights to this document are hereby relinquished to Graham Barr.</p>
