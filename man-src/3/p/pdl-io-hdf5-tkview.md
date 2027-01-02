---
title: "PDL::IO::HDF5::tkview(3)"
name: "pdl-io-hdf5-tkview"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf5-tkview/"
description: "PDL::IO::HDF5::tkview – View HDF5 files using perl/tk and PDL::IO::HDF5 modules"
---

<p>PDL::IO::HDF5::tkview – View HDF5 files using perl/tk and PDL::IO::HDF5 modules</p> <h2>DESCRIPTION</h2>
<p>This is a experimental object to view HDF5 files the PDL::IO::HDF5 module. The HDF files are displayed in a tree structure using Tk::Tree</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk;
 use PDL::IO::HDF5::tkview
 use PDL::IO::HDF5;
 my $mw = MainWindow-&gt;new;
 
 my $h5 = new PDL::IO::HDF5('datafile.h5');  # open HDF5 file object
 my $tkview = new PDL::IO::HDF5::tkview( $mw, $h5);
 
 MainLoop;</code></pre><h2>MEMBER DATA</h2>
<dl> 
<dt>mw</dt> 
<dd>Tk window where the file structure is displayed.</dd> 
<dt>H5obj</dt> 
<dd>PDL::IO::HDF5 Object</dd> 
<dt>hl</dt> 
<dd>Tk Hlist object</dd> 
<dt>dataDisplaySub</dt> 
<dd>Sub ref to execute when a dataset is double-clicked. This defaults to a print of the dataset. See dataDisplaySubSet for details. <p>Tk Hlist object</p> </dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>PDL::IO::HDF5::tkview Constructor - creates new object</p>
<p><b>Usage:</b></p>

<pre> $tkview = new PDL::IO::HDF5::tkview( $mw, $H5obj);
 
    Where:
        $mw     Tk window 
        $H5obj  PDL::IO::HDF5::Object
</pre> <h3>dataDisplaySubSet</h3>
<p>Set the dataDisplaySub data member.</p>
<p><b>Usage:</b></p>

<pre> # Data Display sub to call when a dataset is double-clicked
 my $dataDisplay = sub{ my $data = $_[0]; print &quot;I'm Displaying This $data\n&quot;;};
 $tkview-&gt;dataDisplaySubSet($dataDisplay);
</pre>
<p>The dataDisplaySub data member is a perl sub ref that is called when a dataset is double-clicked. This data member is initially set to just print the dataset's data to the command line. Using the dataDisplaySubSet method, different actions for displaying the data can be &quot;plugged-in&quot;.</p> <h3>activateCmd</h3>
<p>Internal Display method invoked whenever a tree element is activated (i.e. double-clicked). This method does nothing unless a dataset element has been selected. It that cases it calls $self-&gt;dataDisplaySub with the data.</p>
