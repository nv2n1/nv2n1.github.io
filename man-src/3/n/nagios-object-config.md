---
title: "Nagios::Object::Config(3)"
name: "nagios-object-config"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nagios-object-config/"
description: "Nagios::Object::Config – Perl objects to represent Nagios configuration"
---

<p>Nagios::Object::Config – Perl objects to represent Nagios configuration</p> <h2>DESCRIPTION</h2>
<p>This is a module for parsing and processing Nagios object configuration files into perl objects.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new configuration object. If Version is not specified, the already weak validation will be weakened further to allow mixing of Nagios 1.0 and 2.0 configurations. For now, the minor numbers of Version are ignored. Do not specify any letters as in '2.0a1'. <p>To enable regular expression matching, use either the &quot;regexp_matching&quot; or &quot;true_regexp_matching&quot; arguments to <b>new()</b>. See <b>enable_regexp_matching()</b> and <b>enable_true_regexp_matching()</b> below.</p>  <pre> my $objects = Nagios::Object::Config-&gt;new();
 my $objects = Nagios::Object::Config-&gt;new( Version =&gt; 1.2 );
 my $objects = Nagios::Object::Config-&gt;new(
                    Version =&gt; 2.0,
                    regexp_matching =&gt; 1,
                    true_regexp_matching =&gt; 2
 );
    </pre> </dd> 
<dt><b>parse()</b></dt> 
<dd>Parse a nagios object configuration file into memory. Although Nagios::Objects will be created, they are not really usable until the <b>register()</b> method is called.  <pre> $parser-&gt;parse( &quot;myfile.cfg&quot; );
    </pre> </dd> 
<dt><b>find_object()</b></dt> 
<dd>Search through the list of objects' names and return the first match. The second argument is optional. Always using it can considerably reduce the size of the list to be searched, so it is recommended.  <pre> my $object = $parser-&gt;find_object( &quot;localhost&quot; );
 my $object = $parser-&gt;find_object( &quot;oracle&quot;, &quot;Nagios::Service&quot; );
    </pre> </dd> 
<dt><b>find_objects()</b></dt> 
<dd>Search through the list of objects' names and return all the matches. The second argument is required.  <pre> my @object_list = $parser-&gt;find_objects( &quot;load&quot;, &quot;Nagios::Service&quot; );
    </pre> </dd> 
<dt><b>find_objects_by_regex()</b></dt> 
<dd>Search through the list of objects' names and return a list of matches. The first argument will be evaluated as a regular expression. The second argument is required and specifies what kind of object to search for. <p>The regular expressions are created by translating the &quot;*&quot; to &quot;.*?&quot; and &quot;?&quot; to &quot;.&quot;. For now (v0.9), this code completely ignores Nagios's use_regexp_matching and use_true_regexp_matching and does full RE matching all the time.</p>  <pre> my @objects = $parser-&gt;find_objects_by_regex( &quot;switch_*&quot;, &quot;Nagios::Host&quot; );
 my @objects = $parser-&gt;find_objects_by_regex( &quot;server0?&quot;, &quot;Nagios::Host&quot; );
    </pre> </dd> 
<dt><b>all_objects_for_type()</b></dt> 
<dd>Obtain a reference to all objects of the specified Nagios object type. <p>Usage: $objects = all_objects_for_type($object_type)</p> <p>Parameters: <br/> $object_type - A specific Nagios object type, i.e. &quot;Nagios::Contact&quot;..</p> <p>Returns: <br/> A reference to an array of references to all objects of the specified <br/> type associated with this configuration. Objects of this type added <br/> to the configuration following the call to this method _will_ be <br/> accessible through this reference after the fact.</p>  <pre>    Note that the array reference by the return value may be empty.
    </pre> <p>Example:</p>  <pre>    my $contacts = $config-&gt;all_objects_for_type(&quot;Nagios::Contact&quot;);
    if (scalar(@$contacts) == 0) {
        print &quot;No contacts have yet been defined\n&quot;;
    } else {
        foreach $contact (@$contacts) {
            ...
        }
    }
    </pre> </dd> 
<dt><b>all_objects()</b></dt> 
<dd>Returns an arrayref with all objects parsed from the config in it.  <pre> my $everything = $config-&gt;all_objects;
    </pre> </dd> 
<dt><b>find_attribute()</b></dt> 
<dd>Search through the objects parsed thus far, looking for a particular textual name. When found, return that object. If called with two arguments, it will search through all objects currently loaded until a match is found. A third argument may specify the type of object to search for, which may speed up the search considerably.  <pre> my $object = $parser-&gt;find_attribute( &quot;command_name&quot;, &quot;check_host_alive&quot; );
 my $object = $parser-&gt;find_attribute( &quot;command_name&quot;, &quot;check_host_alive&quot;, 'Nagios::Host' );
    </pre> </dd> 
<dt><b>resolve()</b></dt> 
<dd>Resolve the template for the specified object. Templates will not work until this has been done.  <pre> $parser-&gt;resolve( $object );
    </pre> </dd> 
<dt><b>register()</b></dt> 
<dd>Examine all attributes of an object and link all of it's references to other Nagios objects to their respective perl objects. If this isn't called, some methods will return the textual name instead of a perl object.  <pre> $parser-&gt;register( $host_object );
 my $timeperiod_object = $host_object-&gt;notification_period;
    </pre> </dd> 
<dt><b>resolve_objects()</b></dt> 
<dd>Resolve all objects currently loaded into memory. This can be called any number of times without corruption.  <pre> $parser-&gt;resolve_objects();
    </pre> </dd> 
<dt><b>register_objects()</b></dt> 
<dd>Same deal as <b>resolve_objects()</b>, but as you'd guess, it registers all objects currently loaded into memory.  <pre> $parser-&gt;register_objects();
    </pre> </dd> 
<dt><b>enable_regexp_matching()</b>/<b>disable_regexp_matching()</b></dt> 
<dd>This correlates to the &quot;use_regexp_matching&quot; option in nagios.cfg. When this option is enabled, Nagios::Object::Config will translate &quot;*&quot; to &quot;.*?&quot; and &quot;?&quot; to &quot;.&quot; and evaluate the result as a perl RE, anchored at both ends for any value that can point to multiple other objects (^ and $ are added to either end).  <pre> $parser-&gt;enable_regexp_matching;
 $parser-&gt;disable_regexp_matching;
    </pre> </dd> 
<dt><b>enable_true_regexp_matching()</b>/<b>disable_true_regexp_matching()</b></dt> 
<dd>This correlates to the &quot;use_true_regexp_matching&quot; option in nagios.cfg. This is very similar to the <b>enable_regexp_matching()</b> option, but matches more data and allows more powerful RE syntax. These modules will allow you the full power of perl RE's - this is probably more than is available in Nagios, so don't blame me if something works here but not in Nagios (it's usually the other way around anyways). <p>The generated RE's have the same translation as above, but do not have the anchors to ^ and $.</p> <p>This option always supercedes enable_regexp_matching.</p>  <pre> $parser-&gt;enable_true_regexp_matching;
 $parser-&gt;disable_true_regexp_matching;
    </pre> </dd> 
<dt><b>list_hosts()</b>, <b>list_hostgroups()</b>, etc.</dt> 
<dd>Returns an array/arrayref of objects of the given type.  <pre> $config-&gt;list_hosts
 $config-&gt;list_hostgroups
 $config-&gt;list_services
 $config-&gt;list_timeperiods
 $config-&gt;list_commands
 $config-&gt;list_contacts
 $config-&gt;list_contactgroups
 $config-&gt;list_hostdependencies
 $config-&gt;list_servicedependencies
 $config-&gt;list_hostescalations
 $config-&gt;list_hostgroupescalations
 $config-&gt;list_serviceescalations
 $config-&gt;list_servicegroups
 $config-&gt;list_hostextinfo
 $config-&gt;list_serviceextinfo
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Tobey &lt;tobeya@cpan.org&gt; Contributions From: <br/> Lynne Lawrence (API &amp; bugs)</p>
