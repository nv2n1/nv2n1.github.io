---
title: "Date::Manip::Obj(3)"
name: "date-manip-obj"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-obj/"
description: "Date::Manip::Obj – Base class for Date::Manip objects"
---

<p>Date::Manip::Obj – Base class for Date::Manip objects</p> <h2>SYNOPSIS</h2>
<p>The Date::Manip::Obj class is the base class used for the following Date::Manip classes:</p><dl> 
<dt>Date::Manip::Base</dt> 
 
<dt>Date::Manip::TZ</dt> 
 
<dt>Date::Manip::Date</dt> 
 
<dt>Date::Manip::Delta</dt> 
 
<dt>Date::Manip::Recur</dt> 

</dl><p>This module is not intended to be called directly and performs no useful function by itself. Instead, use the various derived classes which inherit from it.</p><h2>DESCRIPTION</h2>
<p>This module contains a set of methods used by all Date::Manip classes listed above.</p>
<p>You should be familiar with the Date::Manip::Objects and Date::Manip::Config documentation.</p>
<p>In the method descriptions below, Date::Manip::Date objects will usually be used as examples, but (unless otherwise stated), all of the classes listed above have the same methods, and work in the same fashion.</p> <h2>METHODS FOR CREATING OBJECTS</h2>
<p>In the examples below, any variable named some variation of $date ($date, $date1, $date2, ...) is a Date::Manip::Date object. Similarly, $delta, $recur, $tz, and $base refer to objects in the appropriate class.</p>
<p>Any $obj variable refers to an object in any of the classes.</p>
<dl> 
<dt><b>new</b></dt> 
<dd>There are two ways to use the new method. They are:  <pre>   $obj2  = new CLASS ($obj1,$string,@parse_opts,\@opts);
   $obj2  = $obj1-&gt;new($string,@parse_opts,\@opts)
    </pre> <p>In both cases, all arguments are optional.</p> <p>Both methods are used to create a new object of a given class. In the first case, <b>CLASS</b> is the class of the new object. For example:</p>  <pre>   $date  = new Date::Manip::Date;
   $delta = new Date::Manip::Delta;
    </pre> <p>In the second method, the class of the new object will be derived from the first object. For example:</p>  <pre>   $date1 = new Date::Manip::Date;
   $date2 = $date1-&gt;new();
    </pre> <p>the class of the second object ($date2) is Date::Manip::Date because that is the class of the object ($date1) used to create it.</p> <p>In both first method (when a $obj1 is passed in) and always in the second method, the new object will share as much information from the old object ($obj1) as possible.</p> <p>For example, if you call either of these:</p>  <pre>   $date2 = new Date::Manip::Date $date1;
   $date2 = $date1-&gt;new();
    </pre> <p>the new date object will use the same embedded Date::Manip::TZ and Date::Manip::Base objects.</p> <p>When specifying CLASS and including an old object, objects do not need to be of the same class. For example, the following are all valid:</p>  <pre>   $date = new Date::Manip::Date $delta;
   $date = new Date::Manip::Date $tz;
    </pre> <p>You can even do:</p>  <pre>   $date = new Date::Manip::Date $base;
    </pre> <p>but this will have to create a completely new Date::Manip::TZ object, which means that optimal performance may not be achieved if a Date::Manip::TZ object already exists.</p> <p>There are two special cases. Either of the following will create a new Date::Manip::Base object for handling multiple configurations:</p>  <pre>   $base2 = new Date::Manip::Base $base1;
   $base2 = $base1-&gt;new();
    </pre> <p>Either of the following will create a new Date::Manip::TZ object with the same Date::Manip::Base object embedded in it:</p>  <pre>   $tz2   = new Date::Manip::TZ $tz1;
   $tz2   = $tz1-&gt;new();
    </pre> <p>The new base object will initially have the same configuration as the original base object, but changing it's configuration will not affect the original base object.</p> <p>If the &quot;\@opts&quot; argument is passed in, it is a list reference containing a list suitable for passing to the <b>config</b> method (described below). In this case, a new Date::Manip::Base object (and perhaps Date::Manip::TZ object) will be created. The new Base object will start as identical to the original one (if a previously defined object was used to create the new object) with the additional options in @opts added.</p> <p>In other words, the following are equivalent:</p>  <pre>   $date  = new Date::Manip::Date $obj,\@opts;
   $base  = $obj-&gt;base();
   $base2 = $base-&gt;new();
   $date = new Date::Manip::Date $base2;
   $date-&gt;config(@opts);
    </pre> <p>It should be noted that the options are applied to the NEW Date::Manip::Base object, not the old one.</p> <p>An optional string ($string and parse opts @parse_opts) may be passed in only when creating a Date::Manip::Date, Date::Manip::Delta, or Date::Manip::Recur object. If passed in when creating a Date::Manip::TZ or Date::Manip::Base object, a warning will be issued, but execution will continue.</p> <p>If the string is included, it will be parsed to give an initial value to the object. This will only be done AFTER any options are handled, so the following are equivalent:</p>  <pre>   $date = new Date::Manip::Date $string,@parse_opts,\@opts;
   $date = new Date::Manip::Date;
   $date-&gt;config(@opts);
   $date-&gt;parse($string,@parse_opts);
    </pre> <p>Once a Date::Manip::Date object (or any object in any other Date::Manip class) is created, it should always be used to create additional objects in order to preserve cached data for optimal performance and memory usage.</p> <p>The one caveat is if you are working with multiple configurations as described in the Date::Manip::Objects document. In that case, you may need to create completely new objects to allow multiple Date::Manip::Base objects to be used.</p> </dd> 
<dt><b>new_config</b></dt> 
<dd> <pre>   $obj2 = $obj1-&gt;new_config($string,\@opts);
    </pre> <p>This creates a new instance with a new Date::Manip::Base object (and possibly a new Date::Manip::TZ object).</p> <p>For example,</p>  <pre>   $date2 = $date1-&gt;new_config();
    </pre> <p>creates a new Date::Manip::Date object with a new Date::Manip::TZ (and Date::Manip::Base) object. Initially, it is the same configuration as the original object.</p> <p>If the object is a Date::Manip::Base object, the following are equivalent:</p>  <pre>   $base2 = $base1-&gt;new_config();
   $base2 = $base1-&gt;new();
    </pre> <p>Both $string and &quot;\@opts&quot; are optional. They are used in the same way they are used in the new method.</p> </dd> 
<dt><b>new_date</b></dt> 
 
<dt><b>new_delta</b></dt> 
 
<dt><b>new_recur</b></dt> 
<dd>These are shortcuts for specifying the class. The following sets of calls are all equivalent:  <pre>   $date  = $obj-&gt;new_date();
   $date  = new Date::Manip::Date($obj);
   $delta = $obj-&gt;new_delta();
   $delta = new Date::Manip::Date($obj);
    </pre> <p>These methods all allow optional &quot;($string,\@opts)&quot; arguments.</p> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt><b>base</b></dt> 
 
<dt><b>tz</b></dt> 
<dd> <pre>   $base = $obj-&gt;base();
    </pre> <p>This returns the Date::Manip::Base object associated with the given object.</p> <p>If $obj is a Date::Manip::Base object, nothing is returned (i.e. it doesn't create a new copy of the object).</p>  <pre>   $tz = $obj-&gt;tz();
    </pre> <p>This returns the Date::Manip::TZ object associated with the given object. If $obj is a Date::Manip::TZ or Date::Manip::Base object, nothing is returned.</p> </dd> 
<dt><b>config</b></dt> 
<dd> <pre>   $obj-&gt;config($var1,$val1,$var2,$val2,...);
    </pre> <p>This will set the value of any configuration variables. Please refer to the Date::Manip::Config manual for a list of all configuration variables and their description.</p> </dd> 
<dt><b>get_config</b></dt> 
<dd> <pre>   @var = $obj-&gt;get_config();
   $val = $obj-&gt;get_config($var1);
   @val = $obj-&gt;get_config($var1,$var2,...);
    </pre> <p>This queries the current config values. With no argument, it will return the list of config variables (all lowercase).</p> <p>With one or more arguments, it returns the current values for the config variables passed in (case insensitive).</p> </dd> 
<dt><b>err</b></dt> 
<dd> <pre>   $err = $obj-&gt;err();
    </pre> <p>This will return the full error message if the previous operation failed for any reason.</p>  <pre>   $obj-&gt;err(1);
    </pre> <p>will clear the error code.</p> </dd> 
<dt><b>is_date</b></dt> 
 
<dt><b>is_delta</b></dt> 
 
<dt><b>is_recur</b></dt> 
<dd> <pre>   $flag = $obj-&gt;is_date();
    </pre> <p>Returns 0 or 1, depending on the object. For example, a Date::Manip::Date object returns 1 with the is_date method, and 0 for the other two.</p> </dd> 
<dt><b>version</b></dt> 
<dd> <pre>   $vers = $obj-&gt;version($flag);
    </pre> <p>This returns the version of Date::Manip.</p> <p>If $flag is passed in, and $obj is not a Date::Manip::Base object, the version and timezone information will be passed back.</p> </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>None known.</p> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
