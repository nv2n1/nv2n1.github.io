---
title: "PDL::IO::HDF::SD(3)"
name: "pdl-io-hdf-sd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf-sd/"
description: "PDL::IO::HDF::SD – PDL interface to the HDF4 SD library."
---

<p>PDL::IO::HDF::SD – PDL interface to the HDF4 SD library.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL;
  use PDL::IO::HDF::SD;
  
  #      
  # Creating and writing an HDF file
  #
  # Create an HDF file:
  my $hdf = PDL::IO::HDF::SD-&gt;new("-test.hdf");
  # Define some data
  my $data = sequence(short, 500, 5);
  # Put data in file as 'myData' dataset with the names 
  #    of dimensions ('dim1' and 'dim2')
  $hdf-&gt;SDput("myData", $data , ['dim1','dim2']);
  # Put some local attributes in 'myData'
  #
  # Set the fill value to 0
  my $res = $hdf-&gt;SDsetfillvalue("myData", 0);
  # Set the valid range from 0 to 2000
  $res = $hdf-&gt;SDsetrange("myData", [0, 2000]);
  # Set the default calibration for 'myData' (scale factor = 1, other = 0)
  $res = $hdf-&gt;SDsetcal("myData");
  # Set a global text attribute
  $res = $hdf-&gt;SDsettextattr('This is a global text test!!', "myGText" );
  # Set a local text attribute for 'myData'
  $res = $hdf-&gt;SDsettextattr('This is a local text testl!!', "myLText", "myData" );
  # Set a global value attribute (you can put all values you want)
  $res = $hdf-&gt;SDsetvalueattr( PDL::short( 20 ), "myGValue");
  # Set a local value attribute (you can put all values you want)
  $res = $hdf-&gt;SDsetvalueattr( PDL::long( [20, 15, 36] ), "myLValues", "myData" );
  # Close the file
  $hdf-&gt;close();
  #
  # Reading from an HDF file:
  #
  # Open an HDF file in read only mode:
  my $hdf = PDL::IO::HDF::SD-&gt;new("test.hdf");
  # Get a list of all datasets:
  my @dataset_list = $hdf-&gt;SDgetvariablename();
  # Get a list of the names of all global attributes:
  my @globattr_list = $hdf-&gt;SDgetattributenames();
  # Get a list of the names of all local attributes for a dataset:
  my @locattr_list = $hdf-&gt;SDgetattributenames("myData");
  # Get the value of local attribute for a dataset:
  my $value = $hdf-&gt;SDgetattribut("myLText","myData");
  # Get a PDL var of the entire dataset 'myData':
  my $data = $hdf-&gt;SDget("myData");
  # Apply the scale factor of 'myData'
  $data *= $hdf-&gt;SDgetscalefactor("myData");
  # Get the fill value and fill the PDL var in with BAD:
  $data-&gt;inplace-&gt;setvaltobad( $hdf-&gt;SDgetfillvalue("myData") );
  # Get the valid range of a dataset:
  my @range = $hdf-&gt;SDgetrange("myData");
 
  #Now you can do what you want with your data
  $hdf-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>This library provides functions to read, write, and manipulate HDF4 files with HDF's SD interface.</p>
<p>For more information on HDF4, see http://hdf.ncsa.uiuc.edu/</p>
<p>There have been a lot of changes starting with version 2.0, and these may affect your code. PLEASE see the 'Changes' file for a detailed description of what has been changed. If your code used to work with the circa 2002 version of this module, and does not work anymore, reading the 'Changes' is your best bet.</p>
<p>In the documentation, the terms dataset and SDS (Scientific Data Set) are used interchangeably.</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<pre>    Open or create a new HDF object.
</pre>

<pre>    Arguments:
        1 : The name of the file.
            if you want to write to it, prepend the name with the '+' character : &quot;+name.hdf&quot;
            if you want to create it, prepend the name with the '-' character : &quot;-name.hdf&quot;
            otherwise the file will be open in read only mode
    
    Returns the hdf object (die on error)
</pre>

<pre>    my $hdf = PDL::IO::HDF::SD-&gt;new(&quot;file.hdf&quot;);
</pre> <h3>Chunking</h3>
<pre>    Accessor for the chunking mode on this HDF file.
    
    'Chunking' is an internal compression and tiling the HDF library can
        perform on an SDS.
        
    This variable only affects they way SDput() works, and is ON by default.
    
    The code modifications enabled by this flag automatically partition the 
        dataset to chunks of at least 100x100 values in size. The logic on this
        is pretty fancy, and would take a while to doc out here. If you
        _really_ have to know how it auto-partitions the data, then look at
        the code.
    
    Someday over the rainbow, I'll add some features for better control of the
        chunking parameters, if the need arises. For now, it's just stupid easy 
        to use.
</pre>

<pre>    Arguments:
        1 (optional): new value for the chunking flag.
</pre>

<pre>    # See if chunking is currently on for this file:
    my $chunkvar = $hdf-&gt;Chunking();
    # Turn the chunking off:
    my $newvar = $hdf-&gt;Chunking( 0 );
    
    # Turn the chunking back on:
    my $newvar = $hdf-&gt;Chunking( 1 );
</pre> <h3>SDgetvariablenames</h3>
<pre>    get the list of datasets.
</pre>

<pre>    No arguments
    Returns the list of dataset or undef on error.
</pre>

<pre>    my @DataList = $hdfobj-&gt;SDgetvariablenames();
</pre> <h3>SDgetattributenames</h3>
<pre>    Get a list of the names of the global or SDS attributes.
</pre>

<pre>    Arguments:
        1 (optional) : The name of the SD dataset from which you want to get 
            the attributes. This arg is optional, and without it, it will 
            return the list of global attribute names.
        
    Returns a list of names or undef on error.
</pre>

<pre>    # For global attributes :
    my @attrList = $hdf-&gt;SDgetattributenames();
    # For SDS attributes :
    my @attrList = $hdf-&gt;SDgetattributenames(&quot;dataset_name&quot;);
</pre> <h3>SDgetattribute</h3>
<pre>    Get a global or SDS attribute value.
</pre>

<pre>    Arguments:
        1 : The name of the attribute.
        2 (optional): The name of the SDS from which you want to get the attribute
            value. Without this arg, it returns the global attribute value of that name.
    
    Returns an attribute value or undef on error.
</pre>

<pre>    # for global attributs :
    my $attr = $hdf-&gt;SDgetattribute(&quot;attr_name&quot;);
    # for local attributs :
    my $attr = $hdf-&gt;SDgetattribute(&quot;attr_name&quot;, &quot;dataset_name&quot;);
</pre> <h3>SDgetfillvalue</h3>
<pre>    Get the fill value of an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS from which you want to get the fill value.
    
    Returns the fill value or undef on error.
</pre>

<pre>    my $fillvalue = $hdf-&gt;SDgetfillvalue(&quot;dataset_name&quot;);
</pre> <h3>SDgetrange</h3>
<pre>    Get the valid range of an SDS.
</pre>

<pre>    Arguments:
        1 : the name of the SDS from which you want to get the valid range.
    
    Returns a list of two elements [min, max] or undef on error.
</pre>

<pre>    my @range = $hdf-&gt;SDgetrange(&quot;dataset_name&quot;);
</pre> <h3>SDgetscalefactor</h3>
<pre>    Get the scale factor of an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS from which you want to get the scale factor.
    
    Returns the scale factor or undef on error.
</pre>

<pre>    my $scale = $hdf-&gt;SDgetscalefactor(&quot;dataset_name&quot;);
</pre> <h3>SDgetdimsize</h3>
<pre>    Get the dimensions of a dataset.
</pre>

<pre>    Arguments:
        1 : The name of the SDS from which you want to get the dimensions.
        
    Returns an array of n dimensions with their sizes or undef on error.
</pre>

<pre>    my @dim = $hdf-&gt;SDgetdimsize(&quot;dataset_name&quot;);
</pre> <h3>SDgetunlimiteddimsize</h3>
<pre>    Get the actual dimensions of an SDS with 'unlimited' dimensions.
</pre>

<pre>    Arguments:
        1 : The name of the SDS from which you want to the dimensions.
    
    Returns an array of n dimensions with the dim sizes or undef on error.
</pre>

<pre>    my @dims = $hdf-&gt;SDgetunlimiteddimsize(&quot;dataset_name&quot;);
</pre> <h3>SDgetdimnames</h3>
<pre>    Get the names of the dimensions of a dataset.
</pre>

<pre>    Arguments:
        1 : the name of a dataset you want to get the dimensions'names .
    
    Returns an array of n dimensions with their names or an empty list if error.
</pre>

<pre>    my @dim_names = $hdf-&gt;SDgetdimnames(&quot;dataset_name&quot;);
</pre> <h3>SDgetcal</h3>
<pre>    Get the calibration factor from an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS
    
    Returns (scale factor, scale factor error, offset, offset error, data type), or undef on error.
</pre>

<pre>    my ($cal, $cal_err, $off, $off_err, $d_type) = $hdf-&gt;SDgetcal(&quot;dataset_name&quot;);
</pre> <h3>SDget</h3>
<pre>    Get a the data from and SDS, or just a slice of that SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS you want to get.
        2 (optional): The start array ref of the slice.
        3 (optional): The size array ref of the slice (HDF calls this the 'edge').
        4 (optional): The stride array ref of the slice.
    
    Returns a PDL of data if ok, PDL::null on error.
    
    If the slice arguments are not given, this function will read the entire
        SDS from the file.
    
    The type of the returned PDL variable is the PDL equivalent of what was
        stored in the HDF file.
</pre>

<pre>    # Get the entire SDS:
    my $pdldata = $hdf-&gt;SDget(&quot;dataset_name&quot;);
    # get a slice of the dataset
    my $start = [10,50,10];  # the start position of the slice is [10, 50, 10]
    my $edge = [20,20,20];   # read 20 values on each dimension from @start
    my $stride = [1, 1, 1];  # Don't skip values
    my $pdldata = $hdf-&gt;SDget( &quot;dataset_name&quot;, $start, $edge, $stride );
</pre> <h3>SDsetfillvalue</h3>
<pre>    Set the fill value for an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS.
        2 : The fill value.
    
    Returns true on success, undef on error.
</pre>

<pre>    my $res = $hdf-&gt;SDsetfillvalue(&quot;dataset_name&quot;,$fillvalue);
</pre> <h3>SDsetrange</h3>
<pre>    Set the valid range of an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS
        2 : an anonymous array of two elements : [min, max].
    
    Returns true on success, undef on error.
</pre>

<pre>    my $res = $hdf-&gt;SDsetrange(&quot;dataset_name&quot;, [$min, $max]);
</pre> <h3>SDsetcal</h3>
<pre>    Set the HDF calibration for an SDS.
    
    In HDF lingo, this means to define:
        scale factor
        scale factor error
        offset
        offset error
</pre>

<pre>    Arguments:
        1 : The name of the SDS.
        2 (optional): the scale factor (default is 1)
        3 (optional): the scale factor error (default is 0)
        4 (optional): the offset (default is 0)
        5 (optional): the offset error (default is 0)
    
    Returns true on success, undef on error.
    
    NOTE: This is not required to make a valid HDF SDS, but is there if you want to use it.
</pre>

<pre>    # Create the dataset:
    my $res = $hdf-&gt;SDsetcal(&quot;dataset_name&quot;);
    # To just set the scale factor:
    $res = $hdf-&gt;SDsetcal(&quot;dataset_name&quot;, $scalefactor);
    # To set all calibration parameters:
    $res = $hdf-&gt;SDsetcal(&quot;dataset_name&quot;, $scalefactor, $scale_err, $offset, $off_err);
</pre> <h3>SDsetcompress</h3>
<pre>    Set the internal compression on an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS.
        2 (optional): The gzip compression level ( 1 - 9 ). If not
            specified, then 6 is used.
    
    Returns true on success, undef on failure.
    
    WARNING: This is a fairly buggy feature with many version of the HDF library.
    Please just use the 'Chunking' features instead, as they work far better, and
    are more reliable.
</pre>

<pre>    my $res = $hdf-&gt;SDsetfillvalue(&quot;dataset_name&quot;,$deflate_value);
</pre> <h3>SDsettextattr</h3>
<pre>    Add a text HDF attribute, either globally, or to an SDS.
</pre>

<pre>    Arguments:
        1 : The text you want to add.
        2 : The name of the attribute
        3 (optional): The name of the SDS.
        
    Returns true on success, undef on failure.
</pre>

<pre>    # Set a global text attribute:
    my $res = $hdf-&gt;SDsettextattr(&quot;my_text&quot;, &quot;attribut_name&quot;);
    # Set a local text attribute for 'dataset_name':
    $res = $hdf-&gt;SDsettextattr(&quot;my_text&quot;, &quot;attribut_name&quot;, &quot;dataset_name&quot;);
</pre> <h3>SDsetvalueattr</h3>
<pre>    Add a non-text HDF attribute, either globally, or to an SDS.
</pre>

<pre>    Arguments:
        1 : A pdl of value(s) you want to store.
        2 : The name of the attribute.
        3 (optional): the name of the SDS.
    
    Returns true on success, undef on failure.
</pre>

<pre>    my $attr = sequence( long, 4 );
    # Set a global attribute:
    my $res = $hdf-&gt;SDsetvalueattr($attribute, &quot;attribute_name&quot;);
    # Set a local attribute for 'dataset_name':
    $res = $hdf-&gt;SDsetvalueattr($attribute, &quot;attribute_name&quot;, &quot;dataset_name&quot;);
</pre> <h3>SDsetdimname</h3>
<pre>    Set or rename the dimensions of an SDS.
</pre>

<pre>    Arguments:
        1 : The name of the SDS.
        2 : An anonymous array with the dimensions names. For dimensions you want
            to leave alone, leave 'undef' placeholders.
    
    Returns true on success, undef on failure.
</pre>

<pre>    # Rename all dimensions
    my $res = $hdf-&gt;SDsetdimname(&quot;dataset_name&quot;, ['dim1','dim2','dim3']);
    # Rename some dimensions
    $res = $hdf-&gt;SDsetdimname(&quot;dataset_name&quot;, ['dim1', undef ,'dim3']);
</pre> <h3>SDput</h3>
<pre>    Write to a SDS in an HDF file or create and write to it if it doesn't exist.
</pre>

<pre>    Arguments:
        1 : The name of the SDS.
        2 : A pdl of data.
        3 (optional): An anonymous array of the dim names (only for creation)
        4 (optional): An anonymous array of the start of the slice to store 
            (only for putting a slice)
    Returns true on success, undef on failure.
    
    The datatype of the SDS in the HDF file will match the PDL equivalent as 
        much as possible.
</pre>

<pre>    my $data = sequence( float, 10, 20, 30 ); #any value you want
    # Simple case: create a new dataset with a $data pdl
    my $result = $hdf-&gt;SDput(&quot;dataset_name&quot;, $data);
    # Above, but also naming the dims:
    $res = $hdf-&gt;SDput(&quot;dataset_name&quot;, $data, ['dim1','dim2','dim3']);
    # Just putting a slice in there:
    my $start = [x,y,z];
    $res = $hdf-&gt;SDput(&quot;dataset_name&quot;, $data-&gt;slice(&quot;...&quot;), undef, $start);
</pre> <h3>close</h3>
<pre>    Close an HDF file.
</pre>

<pre>    No arguments.
</pre>

<pre>    my $result = $hdf-&gt;close();
</pre> <h2>CURRENT AUTHOR &amp; MAINTAINER</h2>
<p>Judd Taylor, Orbital Systems, Ltd. judd dot t at orbitalsystems dot com</p> <h2>PREVIOUS AUTHORS</h2>
<p>Patrick Leilde patrick.leilde@ifremer.fr contribs of Olivier Archer olivier.archer@ifremer.fr</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-pdl/">PDL</a></b>(1), <b>PDL::IO::HDF</b>(1).</p>
