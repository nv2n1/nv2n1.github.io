---
title: "NetApp::Filer::Export(3)"
name: "netapp-filer-export"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-filer-export/"
description: "NetApp::Filer::Export – OO Class for representing NFS exports"
---

<p>NetApp::Filer::Export -- OO Class for representing NFS exports</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    my $filer                   = NetApp::Filer-&gt;new({ ... });
    # Filer methods for querying exports:
    my @exports                 = $filer-&gt;get_exports;
    my @temporary_exports       = $filer-&gt;get_temporary_exports;
    my @permanent_exports       = $filer-&gt;get_permanent_exports;
    my @active_exports          = $filer-&gt;get_active_exports;
    my @inactive_exports        = $filer-&gt;get_inactive_exports;
    # Methods for accessing export attributes
    foreach my $export ( @exports ) {
        
    }
    # Methods for changing export attributes</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single NFS export on a NetApp filer, and provides methods for managing them. There are related methods in the NetApp::Filer class for manging exports as a whole, but the methods in this class are specific to a single NFS export.</p> <h3>API specific attributes</h3>
<p>This API also attempts to bring some sanity to how exports are managed, and some consistency to the interface. Most of the attributes of an export are fairly obvious, and they map directly to the options supported by &quot;exportfs&quot; and the /etc/exports file. This API introduces two new attributes: 'type' and 'active';</p>
<p><i>The type attribute</i></p>
<p>In order to distinguish between exports which are temporary (i.e. NOT saved to /etc/exports) and those which are permanent (i.e. ARE saved to /etc/exports), this API support a &quot;type&quot;, which be either of:</p>

<pre>    permanent
    temporary
</pre>
<p>A temporary export is one which was created using &quot;exportfs -io&quot;, and which was not saved to /etc/exports. These exports will not survive a reboot of the filer.</p>
<p>A permanent export is one which is found in /etc/exports.</p>
<p><i>The active attribute</i></p>
<p>Since you can change the export options for a filesystem temporarily (for example, by using the &quot;fencing&quot; option -b, or just manually specifying different options and re-exporting using -io), some permanent exports may not be in effect on the system.</p>
<p>The active attribute is used to track these. If the active attribute is true, then the export is currently in effect. Almost by definition, all temporary exports are always active. However, if a permanent export is not in effect because a temporary export for the same pathname has been created, then such an export is considerd inactive.</p> <h3>Global vs. Limited ro/rw Attributes</h3>
<p>The &quot;ro&quot; and &quot;rw&quot; export options really have two different modes of use. If either option is specified with no &quot;=a[:b[:c...]]&quot; list, then it means ALL hosts. Since this API provides methods for adding and removing entries from those lists, it treats the &quot;all&quot; cases special, by managing thenm as separate attributes.</p>
<p>To specify global readonly or readwrite access, use the following options:</p>

<pre>    ro_all
    rw_all
</pre>
<p>These have boolean values. The &quot;rw&quot; and &quot;ro&quot; attributes/options are ARRAY references, each containing the list of entries for an &quot;rw=&quot; or &quot;ro=&quot; list for managing limited access.</p> <h3>Change and Update Semantics</h3>
<p>There are several methods for changing the attributes of an export object, but in ALL cases, these merely change the object in memory. In order for the attribute change to take effect, the update method must be called, which will generate and execute the appropriate &quot;exportfs&quot; command.</p>
<p>For example, suppose you wanted to remove root access for a specific hostname from all exports on a filer:</p>

<pre>    my $untrusted       = 'unsafe.foo.com';
    my @exports         = $filer-&gt;get_exports;
    foreach my $export ( @exports ) {
        if ( $export-&gt;has_root( $untrusted ) ) {
            $export-&gt;remove_root( $untrusted );
            $export-&gt;update;
        }
    }
</pre>
<p>The &quot;remove_root&quot; method simply removes the entry from the object in memory. The &quot;update&quot; method re-exports that filesystem to make the change take effect on the filer.</p> <h2>METHODS</h2> <h3>get_filer</h3>
<p>Returns the NetApp::Filer object for the filer on which this export exists.</p> <h3>get_type</h3>
<p>Returns a string with one of the following values:</p>

<pre>    temporary
    permanent
</pre>
<p>indicating whether or not this particular export has been written to /etc/exports.</p> <h3>get_active</h3>
<p>Returns a boolean value, false only if the type is &quot;permanent&quot;, and the same export was not found in the list of currently active exports (i.e. not found in the output of &quot;exportfs&quot;). A temporary export is always active, by definition.</p> <h3>get_path</h3>
<p>Returns a string representing the path for the export. Note that this may not necessarily be the same as the actual pathname of the underlying volume or qtree.</p> <h3>get_actual</h3>
<p>Returns a string representing the &quot;actual&quot; path of the underlying volume or qtree for the export. If a volume or qtree as been exported using a different name, this is the actual path of the underlying object. If this export option was not used, this method will return an empty string.</p> <h3>get_nosuid</h3>
<p>Returns a boolean value, indicating whether or not the &quot;nosuid&quot; option is used by the export.</p> <h3>set_nosuid( $boolean )</h3>
<p>This method takes a single argument, interpreted in boolean context, an sets the &quot;nosuid&quot; option for the export.</p> <h3>get_anon</h3>
<p>Returns the value of the &quot;anon&quot; option, if set. Since this option can have the value of &quot;0&quot;, it returns undef when this option has not been set.</p>
<p>WARNING: be careful interpreting this in a simple boolean context. To test whether or not this option has been set use &quot;defined&quot;.</p> <h3>set_anon( $anon )</h3>
<p>Takes a single argument, and sest the &quot;anon&quot; opton to that value. To unset this option, pass an undefined value:</p>

<pre>    $export-&gt;set_anon( undef );
</pre> <h3>get_sec</h3>
<p>Returns a list of the &quot;sec&quot; option values.</p> <h3>set_sec( $arrayref )</h3>
<p>Takes a single argument, an array reference of &quot;sec&quot; values, which can be any of: none, sec, krb5, krb5i, or krb5p. This API does no validation of these values, so if an invalid value is given, this will result in a fatal exception when the &quot;update&quot; method is called.</p> <h3>has_sec( $sec )</h3>
<p>Takes a single string argument, and returns true if that value is found in the list of &quot;sec&quot; options, false otherwise.</p> <h3>add_sec( $sec )</h3>
<p>Takes a single string argument, and adds that value to the list of &quot;sec&quot; options, if not already present.</p> <h3>remove_sec( $sec )</h3>
<p>Takes a single string argument, and removes that value from the list of &quot;sec&quot; options, if present.</p> <h3>get_root</h3>
<p>Returns a list of the &quot;root&quot; option values.</p> <h3>set_root( $arrayref )</h3>
<p>Takes a single argument, an array reference of &quot;root&quot; values, which can be any combination of hostnames, IP addresses, or networks. Again, no data validation is performed, so bogus values will not be detected until the export is updated on the filer, using the &quot;update&quot; method.</p>
<p>To clear the root option entirely, simply pass an empty array reference.</p> <h3>has_root( $root )</h3>
<p>Takes a single string argument, and returns true if that value is found in the list of &quot;root&quot; options, false otherwise.</p> <h3>add_root( $root )</h3>
<p>Takes a single string argument, and adds that value to the list of &quot;root&quot; options, if not already present.</p> <h3>remove_root( $root )</h3>
<p>Takes a single string argument, and removes that value from the list of &quot;root&quot; options, if present.</p> <h3>get_ro_all</h3>
<p>Returns a boolean value, indicating whether or not the &quot;ro_all&quot; option has been set.</p> <h3>set_ro_all( $boolean )</h3>
<p>Takes a single boolean argument, and sets the &quot;ro_all&quot; option to it's value. Setting &quot;ro_all&quot; to a true value will clear the &quot;ro&quot; list, if it exists.</p>
<p>Also, if &quot;ro_all&quot; is true, then the following methods will quietly do nothing:</p>

<pre>    has_ro
    add_ro
    remove_ro
</pre>
<p>The &quot;ro_all&quot; option must be cleared (set to a false value) first.</p> <h3>get_ro</h3>
<p>Returns a list of the &quot;ro&quot; entries, if any. Returns nothing if &quot;ro_all&quot; has been set.</p> <h3>set_ro( $arrayref )</h3>
<p>Takes a single argument, an array reference of &quot;ro&quot; values. Setting the &quot;ro&quot; list explicitly will set clear &quot;ro_all&quot; (set it to a false value).</p> <h3>has_ro( $ro )</h3>
<p>Takes a single argument, and returns true if that value is found in the list of &quot;ro&quot; options, false otherwise. If &quot;ro_all&quot; is true, then it always returns false.</p> <h3>add_ro( $ro )</h3>
<p>Takes a single string argument, and adds that value to the list of &quot;ro&quot; options, if not already present. If &quot;ro_all&quot; is true, then this method will do nothing.</p> <h3>remove_ro( $ro )</h3>
<p>Takes a single string argument, and removes that value from the list of &quot;ro&quot; options, if present. If &quot;ro_all&quot; is true, then this method does nothing.</p> <h3>get_rw_all, set_rw_all, get_rw, set_rw, has_rw, add_rw, remove_rw</h3>
<p>All of these methods behave exactly the same as their &quot;ro&quot; counterparts described immediately above. They apply to the &quot;rw&quot; option, instead of &quot;ro&quot;, but if that isn't obvious...</p> <h3>update</h3>
<p>This method re-exports the export, using &quot;exportfs&quot;. If ANY of the object attributes have been changed programmatically, those changes will not take effect on the filer until this method has been called.</p>
<p>Note that updating an export will not necessarily change it's &quot;type&quot; from temporary to permanent, unless the &quot;type&quot; is explicitly changed.</p> <h3>compare( $export )</h3>
<p>This method takes a single NetApp::Filer::Export object, and compares the current object (that is, the one on which the method was called) to it. If they have the same basic export options, it returns true, otherwise, it returns false. Only the following options are compared:</p>

<pre>    actual
    nosuid
    anon
    sec
    root
    rw/rw_all
    ro/ro_all
</pre>
