---
title: "PDL::IO::HDF5::Dataset(3)"
name: "pdl-io-hdf5-dataset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf5-dataset/"
description: "PDL::IO::HDF5::Dataset – PDL::IO::HDF5 Helper Object representing HDF5 datasets."
---

<p>PDL::IO::HDF5::Dataset – PDL::IO::HDF5 Helper Object representing HDF5 datasets.</p> <h2>DESCRIPTION</h2>
<p>This is a helper-object used by PDL::IO::HDF5 to interface with HDF5 format's dataset objects. Information on the HDF5 Format can be found at the HDF Group's web site at http://www.hdfgroup.org .</p> <h2>SYNOPSIS</h2>
<pre><code>See PDL::IO::HDF5</code></pre><h2>MEMBER DATA</h2>
<dl> 
<dt>ID</dt> 
<dd>ID number given to the dataset by the HDF5 library</dd> 
<dt>name</dt> 
<dd>Name of the dataset.</dd> 
<dt>parent</dt> 
<dd>Ref to parent object (group) that owns this dateset.</dd> 
<dt>fileObj</dt> 
<dd>Ref to the PDL::IO::HDF5 object that owns this object.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>PDL::IO::HDF5::Dataset Constructor - creates new object</p>
<p><b>Usage:</b></p>
<p>This object will usually be created using the calling format detailed in the SYNOPSIS. The following syntax is used by the PDL::IO::HDF5 object to build the object.</p>

<pre>   $a = new PDL::IO::HDF5:Dataset( name =&gt; $name, parent =&gt; $parent,
           fileObj =&gt; $fileObj);
  Args:
  $name        Name of the dataset
  $parent        Parent Object that owns this dataset
  $fileObj                        PDL::HDF object that owns this dateset.
</pre> <h3>DESTROY</h3>
<p>PDL::IO::HDF5::Dataset Destructor - Closes the dataset object</p>
<p><b>Usage:</b></p>

<pre>   No Usage. Automatically called
</pre> <h3>set</h3>
<p>Write data to the HDF5 dataset</p>
<p><b>Usage:</b></p>

<pre> $dataset-&gt;set($pdl, unlimited =&gt; 1);     # Write the array data in the dataset
     Options:
     unlimited     If present, the dataset is created with unlimited dimensions.
</pre> <h3>get</h3>
<p>Get data from a HDF5 dataset to a PDL</p>
<p><b>Usage:</b></p>

<pre> $pdl = $dataset-&gt;get;     # Read the Array from the HDF5 dataset, create a PDL from it
                #  and put in $pdl
                           # Assuming $dataset is three dimensional
                           # with dimensions (20,100,90)
</pre>
<p>The <i>get</i> method can also be used to obtain particular slices or hyperslabs of the dataset array. For example, if $dataset is three dimensional with dimensions (20,100,90) then we could do:</p>

<pre> $start=pdl([0,0,0]);      # We begin the slice at the very beginning
 $end=pdl([19,0,0]);       # We take the first vector of the array,
 $stride=pdl([2,1,1]);     # taking only every two values of the vector
 $pdl = $dataset-&gt;get($start,$end,[$stride]); # Read a slice or
                           # hyperslab from the HDF5 dataset.
                           # $start, $end and optionally $stride
                           # should be PDL vectors with length the
                           # number of dimensions of the dataset.
                           # $start gives the starting coordinates
                           # in the array.
                           # $end gives the ending coordinate
                           # in the array
                           # $stride gives the steps taken from one
                           # coordinate to the next of the slice
</pre>
<p>The mapping of HDF5 datatypes in the file to PDL datatypes in memory will be according to the following table.</p>

<pre> HDF5 File Type        PDL Type
 ------------------------               -----------------
 PDL::IO::HDF5::H5T_C_S1()  =&gt;      PDL::Char Object    (Special Case for Char Strings)
 PDL::IO::HDF5::H5T_STD_I8BE()   =&gt; $PDL::Types::PDL_SB,
 PDL::IO::HDF5::H5T_STD_I8LE()   =&gt; $PDL::Types::PDL_SB,
 PDL::IO::HDF5::H5T_STD_U8BE()   =&gt; $PDL::Types::PDL_B,
 PDL::IO::HDF5::H5T_STD_U8LE()   =&gt; $PDL::Types::PDL_B,
 PDL::IO::HDF5::H5T_STD_I16BE()  =&gt; $PDL::Types::PDL_S,
 PDL::IO::HDF5::H5T_STD_I16LE()  =&gt; $PDL::Types::PDL_S,
 PDL::IO::HDF5::H5T_STD_U16BE()  =&gt; $PDL::Types::PDL_U,
 PDL::IO::HDF5::H5T_STD_U16LE()  =&gt; $PDL::Types::PDL_U,
 PDL::IO::HDF5::H5T_STD_I32BE()  =&gt; $PDL::Types::PDL_L,
 PDL::IO::HDF5::H5T_STD_I32LE()  =&gt; $PDL::Types::PDL_L,
 PDL::IO::HDF5::H5T_STD_U32LE()  =&gt; $PDL::Types::PDL_UL,
 PDL::IO::HDF5::H5T_STD_U32BE()  =&gt; $PDL::Types::PDL_UL,
 PDL::IO::HDF5::H5T_STD_I64LE()  =&gt; $PDL::Types::PDL_LL,
 PDL::IO::HDF5::H5T_STD_I64BE()  =&gt; $PDL::Types::PDL_LL,
 PDL::IO::HDF5::H5T_STD_U64LE()  =&gt; $PDL::Types::PDL_ULL,
 PDL::IO::HDF5::H5T_STD_U64BE()  =&gt; $PDL::Types::PDL_ULL,
 PDL::IO::HDF5::H5T_IEEE_F32BE() =&gt; $PDL::Types::PDL_F,
 PDL::IO::HDF5::H5T_IEEE_F32LE() =&gt; $PDL::Types::PDL_F,
 PDL::IO::HDF5::H5T_IEEE_F64BE() =&gt; $PDL::Types::PDL_D,
 PDL::IO::HDF5::H5T_IEEE_F64LE() =&gt; $PDL::Types::PDL_D
</pre>
<p>For HDF5 File types not in this table, this method will attempt to map it to the default PDL type PDL_D.</p>
<p>If the dataset being read is a scalar reference, the referenced dataset region will be read instead.</p>
<p><b>Note:</b></p>
<p>Character arrays are returned as the special PDL::Char fixed-length string type. For fixed-length HDF5 string arrays, this is a direct mapping to the PDL::Char datatype. For HDF5 variable-length string arrays, the data is converted to a fixed-length character array, with a string size equal to the maximum size of all the strings in the array.</p> <h3>dims</h3>
<p>Get the dims for a HDF5 dataset. For example, a 3 x 4 array would return a perl array (3,4);</p>
<p><b>Usage:</b></p>

<pre> @pdl = $dataset-&gt;dims;    # Get an array of dims.
</pre> <h3>attrSet</h3>
<p>Set the value of an attribute(s)</p>
<p>Attribute types supported are null-terminated strings and PDL matrices</p>
<p><b>Usage:</b></p>

<pre>   $dataset-&gt;attrSet( 'attr1' =&gt; 'attr1Value',
           'attr2' =&gt; 'attr2 value',
                    'attr3' =&gt; $pdl,
        .
        .
        .
       );
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>attrDel</h3>
<p>Delete attribute(s)</p>
<p><b>Usage:</b></p>

<pre> $dataset-&gt;attrDel( 'attr1',
              'attr2',
        .
        .
        .
       );
</pre>
<p>Returns undef on failure, 1 on success.</p> <h3>attrs</h3>
<p>Get a list of all attribute names associated with a dataset</p>
<p><b>Usage:</b></p>

<pre>   @attrs = $dataset-&gt;attrs;
</pre> <h3>attrGet</h3>
<p>Get the value of an attribute(s)</p>
<p>Currently the attribute types supported are null-terminated strings and PDLs.</p>
<p><b>Usage:</b></p>

<pre>   my @attrs = $dataset-&gt;attrGet( 'attr1', 'attr2');
</pre> <h3>IDget</h3>
<p>Returns the HDF5 library ID for this object</p>
<p><b>Usage:</b></p>

<pre> my $ID = $dataSetObj-&gt;IDget;
</pre> <h3>nameGet</h3>
<p>Returns the HDF5 Dataset Name for this object.</p>
<p><b>Usage:</b></p>

<pre> my $name = $datasetObj-&gt;nameGet;
</pre>
