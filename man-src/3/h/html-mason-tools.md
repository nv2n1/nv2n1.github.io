---
title: "HTML::Mason::Tools(3)"
name: "html-mason-tools"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-tools/"
description: "HTML::Mason::Tools – Function library used internally in Mason"
---

<p>HTML::Mason::Tools – Function library used internally in Mason</p> <h2>DESCRIPTION</h2>
<p>This module contains exportable functions that are intended to be used by other Mason modules.</p>
<p>The documentation here is primarily intended to be used by Mason core developers.</p>
<p>Others who choose to use these functions do so at their own risk, as they may change from release to release. You have been warned.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>read_file</dt> 
<dd>This function takes a file name and an optional argument indicating whether or not to open the final in binary mode. It will return the entire contents of the file as a scalar.</dd> 
<dt>paths_eq</dt> 
<dd>Given to paths, this function indicates whether they represent the same location on the filesystem. It does not account for symlinks.</dd> 
<dt>compress_path</dt> 
<dd>This turns a component path into a filesystem-friendly path by escaping potentially meaningful characters.</dd> 
<dt>absolute_comp_path</dt> 
<dd>Given a component path and a directory path, this function returns the absolute component path, prepending the directory path if needed.</dd> 
<dt>mason_canonpath</dt> 
<dd>This function cleans up a component path and returns its canonical version. It is largely the same as File::Spec::Unix::canonpath, with a few additional cleanups.</dd> 
<dt>pkg_installed</dt> 
<dd>Given a module name, this function returns true or false to indicate whether or not a corresponding <i>.pm</i> file exists.</dd> 
<dt>pkg_loaded</dt> 
<dd>Given a module name, this function returns true or false to indicate whether or not the module has been loaded into memory.</dd> 
<dt>load_pkg</dt> 
<dd>Given a module name, this function attempts to load it. It takes an additional boolean parameter indicating whether or not to throw an exception if the module cannot be found. By default, if the module cannot be found, this function simply returns false. <p>All errors generate exceptions no matter what.</p> <p>If the module is loaded successfully, this function returns true.</p> </dd> 
<dt>taint_is_on</dt> 
<dd>Returns a boolean value indicating whether taint mode is on or not.</dd> 
<dt>coerce_to_array</dt> 
<dd>Given a scalar, which may be a reference, this function attempts to return an array. It throws an HTML::Mason::Exception::Params exception if this can't be done. <p>This function is called from the generated component code as part of a component's argument handling.</p> </dd> 
<dt>coerce_to_hash</dt> 
<dd>Given a scalar, which may be a reference, this function attempts to return a hash. It throws an HTML::Mason::Exception::Params exception if this can't be done. <p>This function is called from the generated component code as part of a component's argument handling.</p> </dd> 
<dt>checksum</dt> 
<dd>Computes a simple checksum of a string. Used for Compiler::object_id.</dd>
</dl>
