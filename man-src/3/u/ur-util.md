---
title: "UR::Util(3)"
name: "ur-util"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-util/"
description: "UR::Util – Collection of utility subroutines and methods"
---

<dl> 
<dt>path_relative_to</dt> 
<dd> <pre>  $rel_path = UR::Util::path_relative_to($base, $target);
    </pre> <p>Returns the pathname to $target relative to $base. If $base and $target are the same, then it returns '.'. If $target is a subdirectory of of $base, then it returns the portion of $target that is unique compared to $base. If $target is not a subdirectory of $base, then it returns a relative pathname starting with $base.</p> </dd> 
<dt>generate_readwrite_methods</dt> 
<dd> <pre>  UR::Util-&gt;generate_readwrite_methods
  (
      some_scalar_property =&gt; 1,
      some_array_property =&gt; []
  );
    </pre> <p>This method generates accessor/set methods named after the keys of its hash argument. The type of function generated depends on the default value provided as the hash key value. If the hash key is a scalar, a scalar method is generated. If the hash key is a reference to an array, an array method is generated.</p> <p>This method does not overwrite class methods that already exist.</p> </dd> 
<dt>generate_readwrite_methods_override</dt> 
<dd> <pre>  UR::Util-&gt;generate_readwrite_methods_override
  (
      some_scalar_property =&gt; 1,
      some_array_property =&gt; []
  );
    </pre> <p>Same as generate_readwrite_function except that we force the functions into the namespace even if the function is already defined</p> </dd> 
<dt>generate_readonly_methods</dt> 
<dd> <pre>  UR::Util-&gt;generate_readonly_methods
  (
      some_scalar_property =&gt; 1,
      some_array_property =&gt; []
  );
    </pre> <p>This method generates accessor methods named after the keys of its hash argument. The type of function generated depends on the default value provided as the hash key value. If the hash key is a scalar, a scalar method is generated. If the hash key is a reference to an array, an array method is generated.</p> <p>This method does not overwrite class methods that already exist.</p> </dd> 
<dt>object</dt> 
<dd> <pre>  my $o = UR::Util::object($something);
    </pre> <p>Return the object form of the supplied argument. For regular objects, it returns the argument unchanged. For singleton class names, it returns the instance of the Singleton. For other class names, it throws an exception.</p> </dd> 
<dt>mapreduce_grep</dt> 
<dd> <pre>    my @matches = UR::Util-&gt;map_reduce_grep { shift-&gt;some_test } @candidates;
    </pre> <p>Works similar to the Perl &quot;grep&quot; builtin, but in a possibly-parallel fashion. If the environment variable UR_NR_CPU is set to a number greater than one, it will fork off child processes to perform the test on slices of the input list, collect the results, and return the matching items as a list.</p> <p>The test function is called with a single argument, an item from the list to be tested, and should return a true of false value.</p> </dd>
</dl> <h2>NAME</h2>
<p>UR::Util - Collection of utility subroutines and methods</p> <h2>DESCRIPTION</h2>
<p>This package contains subroutines and methods used by other parts of the infrastructure. These subs are not likely to be useful to outside code.</p>
