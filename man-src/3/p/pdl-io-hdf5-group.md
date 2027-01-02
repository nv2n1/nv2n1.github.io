---
title: "PDL::IO::HDF5::Group(3)"
name: "pdl-io-hdf5-group"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf5-group/"
description: "PDL::IO::HDF5::Group – PDL::IO::HDF5 Helper Object representing HDF5 groups."
---

<p>PDL::IO::HDF5::Group – PDL::IO::HDF5 Helper Object representing HDF5 groups.</p> <h2>DESCRIPTION</h2>
<p>This is a helper-object used by PDL::IO::HDF5 to interface with HDF5 format's group objects. Information on the HDF5 Format can be found at the HDF Group's web site at http://www.hdfgroup.org .</p> <h2>SYNOPSIS</h2>
<pre><code>See PDL::IO::HDF5</code></pre><h2>MEMBER DATA</h2>
<dl> 
<dt>ID</dt> 
<dd>ID number given to the group by the HDF5 library</dd> 
<dt>name</dt> 
<dd>Name of the group. (Absolute to the root group '/'. e.g. /maingroup/subgroup)</dd> 
<dt>parent</dt> 
<dd>Ref to parent object (file or group) that owns this group.</dd> 
<dt>fileObj</dt> 
<dd>Ref to the PDL::IO::HDF5 object that owns this object.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>PDL::IO::HDF5::Group Constructor - creates new object</p>
<p><b>Usage:</b></p>
<p>This object will usually be created using the calling format detailed in the SYNOPSIS. The following syntax is used by the PDL::IO::HDF5 object to build the object.</p>

<pre>   $a = new PDL::IO::HDF5:Group( name =&gt; $name, parent =&gt; $parent,
                              fileObj =&gt; $fileObj );
        Args:
        $name                           Name of the group (relative to the parent)
        $parent                         Parent Object that owns this group
        $fileObj                        PDL::HDF (Top Level) object that owns this group.
</pre> <h3>DESTROY</h3>
<p>PDL::IO::HDF5 Destructor - Closes the HDF5::Group Object.</p>
<p><b>Usage:</b></p>

<pre>   No Usage. Automatically called
</pre> <h3>attrSet</h3>
<p>Set the value of an attribute(s)</p>
<p>Supports null-terminated strings, integers and floating point scalar and 1D array attributes.</p>
<p><b>Usage:</b></p>

<pre>   $group-&gt;attrSet( 'attr1' =&gt; 'attr1Value',
                    'attr2' =&gt; 'attr2 value', 
                    'attr3' =&gt; $pdl,
                    .
                    .
                    .
                   );
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>attrGet</h3>
<p>Get the value of an attribute(s)</p>
<p>Supports null-terminated strings, integer and floating point scalar and 1D array attributes.</p>
<p><b>Usage:</b></p>

<pre>   my @attrs = $group-&gt;attrGet( 'attr1', 'attr2');
</pre> <h3>attrDel</h3>
<p>Delete attribute(s)</p>
<p><b>Usage:</b></p>

<pre>   $group-&gt;attrDel( 'attr1', 
                    'attr2',
                    .
                    .
                    .
                   );
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>attrs</h3>
<p>Get a list of all attribute names in a group</p>
<p><b>Usage:</b></p>

<pre>   @attrs = $group-&gt;attrs;
</pre> <h3>dataset</h3>
<p>Open an existing or create a new dataset in a group.</p>
<p><b>Usage:</b></p>

<pre>   $dataset = $group-&gt;dataset('newdataset');
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>datasets</h3>
<p>Get a list of all dataset names in a group. (Relative to the current group)</p>
<p><b>Usage:</b></p>

<pre>   @datasets = $group-&gt;datasets;
</pre> <h3>group</h3>
<p>Open an existing or create a new group in an existing group.</p>
<p><b>Usage:</b></p>

<pre>   $newgroup = $oldgroup-&gt;group(&quot;newgroup&quot;);
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>groups</h3>
<p>Get a list of all group names in a group. (Relative to the current group)</p>
<p><b>Usage:</b></p>

<pre>   @groupNames = $group-&gt;groups;
</pre> <h3>_buildAttrIndex</h3>
<p>Internal Recursive Method to build the attribute index hash for the object</p>
<p>For the purposes of indexing groups by their attributes, the attributes are applied hierarchial. i.e. any attributes of the higher level groups are assumed to be apply for the lower level groups.</p>
<p><b>Usage:</b></p>

<pre>   $group-&gt;_buildAttrIndex($index, $currentAttrs);
    
 Input/Output:
         $index:        Total Index hash ref
         $currentAttrs: Hash refs of the attributes valid 
                        for the current group.
</pre> <h3>IDget</h3>
<p>Returns the HDF5 library ID for this object</p>
<p><b>Usage:</b></p>

<pre> my $ID = $groupObj-&gt;IDget;
</pre> <h3>nameGet</h3>
<p>Returns the HDF5 Group Name for this object. (Relative to the root group)</p>
<p><b>Usage:</b></p>

<pre> my $name = $groupObj-&gt;nameGet;
</pre> <h3>reference</h3>
<p>Creates a reference to a region of a dataset.</p>
<p><b>Usage:</b></p>

<pre>  $groupObj-&gt;reference($referenceName,$datasetObj,@regionStart,@regionCount);
</pre>
<p>Create a reference named $referenceName within the group $groupObj to a subroutine of the dataset $datasetObj. The region to be referenced is defined by the @regionStart and @regionCount arrays.</p> <h3>unlink</h3>
<p>Unlink an object from a group.</p>
<p><b>Usage:</b></p>

<pre>  $groupObj-&gt;unlink($objectName);
</pre>
<p>Unlink the named object from the group.</p>
