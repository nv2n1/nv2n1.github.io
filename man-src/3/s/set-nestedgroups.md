---
title: "Set::NestedGroups(3)"
name: "set-nestedgroups"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-nestedgroups/"
description: "Set::NestedGroups – grouped data eg ACL's, city/state/country etc"
---

<p>Set::NestedGroups – grouped data eg ACL's, city/state/country etc</p> <h2>SYNOPSIS</h2>
<pre><code>  use Set::NestedGroups;
  $nested = new Set::NestedGroups;
  $nested-&gt;add('user','group');
  $nested-&gt;add('group','parentgroup');
  do_something() if($nested-&gt;member('user','parentgroup'));</code></pre><h2>DESCRIPTION</h2>
<p>Set::NestedGroups gives an implementation of nested groups, access control lists (ACLs) would be one example of nested groups.</p>
<p>For example, if Joe is a Manager, and Managers have access to payroll, you can create an ACL which implements these rules, then ask the ACL if Joe has access to payroll.</p>
<p>Another example, you may wish to track which city, state and country people are in, by adding people to cities, cities to states, and states to countries.</p> <h2>CONSTRUTORS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>creates a new Set::NestedGroups object.</dd> 
<dt>new( fh )</dt> 
<dd>creates a new Set::NestedGroups object, the object will be initialized using data read from this handle. For details on the format, see the <b>save()</b> method</dd> 
<dt>new( $sth )</dt> 
<dd>creates a new Set::NestedGroups object, the object will be initialized using data read using this this DBI statement handle. For details on the format, see the <b>save()</b> method</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add ( $member, $group)</dt> 
<dd>adds a member to a group. The group will be created if it doesn't already exist.</dd> 
<dt>remove ( $member, $group )</dt> 
<dd>removes a member from a group. If this was the last member in this group, then the group will be deleted. If the member was only in this group, then the member will be deleted.</dd> 
<dt>save(FILEHANDLE)</dt> 
<dd>Outputs the object to the given filehandle, which must be already open in write mode. <p>The format is compatible with the format used by CGI, and can be used with new to initialize a new object;</p> <p>Returns true if successfully wrote the data, or false if something went wrong (usually that meant that the handle wasn't already open in write mode).</p> </dd> 
<dt>save($sth)</dt> 
<dd>Saves the object to a DBI database. This can be used with new to initialize a new object. The $sth should be expecting 2 values, in this fashion:  <pre>  $sth = $dbh-&gt;prepare('insert into acl values (?,?)')
  $acl-&gt;save($dbh);
  $sth-&gt;finish();
  $sth = $dbh-&gt;prepare('select * from acl');
  $newacl=new ACL($sth);
    </pre> <p>Returns true if successfully wrote the data, or false if something went wrong.</p> </dd> 
<dt>member ( $member, $group )</dt> 
<dd>Returns true if $member is a member of $group.</dd> 
<dt>member ( $member )</dt> 
<dd>returns true if $member exists in any group.</dd> 
<dt>group ( $group )</dt> 
<dd>returns true if $group exists</dd> 
<dt>groups ( $member, %options )</dt> 
<dd>Returns the groups that $member belongs to. Options are explained below.</dd> 
<dt>members ( $group , %options )</dt> 
<dd>Returns the members of $group. Keep on reading for the options</dd> 
<dt>list(%options)</dt> 
<dd>Returns a Set::NestedGroups::Member object that will output an list of the members &amp; groups. This could be considered a calling of <b>groups()</b> on each member, except this is more efficient. <p>The object can be used as follows.</p>  <pre>  $list=$nested-&gt;list();
  for(my $i=0;$i&lt;$list-&gt;rows();$i++){
    my ($member,$group)=$list-&gt;next();
    print &quot;$member=$group\n&quot;;   
  }
    </pre> </dd>
</dl> <h3>options</h3>
<p>By default, the above methods give every valid combination. However you might not always want that. Therefore there are options which can prevent return of certain values.</p>
<p>All of these examples presume that 'joe' is a member of 'managers', and 'managers' is a member of payroll, and that you are using only one of these options. You can use all 3, but that gets complicated to explain.</p>
<p>-norecurse=&gt;1</p>
<p>No Recursion is performed, method would ignore payroll, and return only managers.</p>
<p>-nomiddles=&gt;1</p>
<p>Doesn't returns groups 'in the middle', method would ignore mangers, and return only payroll.</p>
<p>-nogroups=&gt;1</p>
<p>Doesn't return members that are groups. This only applies to the <b>list()</b> method, in which case it acts like nomiddles, except on the member instead of the group. list would ignore managers and return joe =&gt; managers , joe =&gt; payroll.</p>
<p>This sounds a lot more confusing than it actually is, once you try it once or twice you'll get the idea.</p> <h2>AUTHOR</h2>
<p>Alan R. Barclay, gorilla@elaine.drink.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), CGI, DBI.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 276:</dt> 
<dd>You forgot a '=back' before '=head1'</dd> 
<dt>Around line 278:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 350:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 378:</dt> 
<dd>=back doesn't take any parameters, but you said =back 2 <p>=back without =over</p> </dd>
</dl>
