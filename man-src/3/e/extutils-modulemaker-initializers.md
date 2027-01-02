---
title: "ExtUtils::ModuleMaker::Initializers(3)"
name: "extutils-modulemaker-initializers"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker-initializers/"
description: "ExtUtils::ModuleMaker::Initializers – Methods used within \"ExtUtils::ModuleMaker::new()\" and \"ExtUtils::ModuleMaker::Interactive::Main_Menu\""
---

<p>ExtUtils::ModuleMaker::Initializers – Methods used within &quot;ExtUtils::ModuleMaker::new()&quot; and &quot;ExtUtils::ModuleMaker::Interactive::Main_Menu&quot;</p> <h2>DESCRIPTION</h2>
<p>The methods described below are 'quasi-private' methods which are called by certain publicly available methods of ExtUtils::ModuleMaker and ExtUtils::ModuleMaker::Interactive. They are 'quasi-private' in the sense that they are not intended to be called by the everyday user of ExtUtils::ModuleMaker. Nothing prevents a user from calling these methods, but they are documented here primarily so that users writing plug-ins for ExtUtils::ModuleMaker will know what methods need to be subclassed. <i>Since they are not part of the public interface, their</i> <i>names and functionality may change in future versions of</i> <i>ExtUtils::ModuleMaker.</i></p>
<p>The methods below are called in &quot;ExtUtils::ModuleMaker::new()&quot; but not in that same package's &quot;complete_build&quot;. For methods called in &quot;complete_build&quot;, please see ExtUtils::ModuleMaker::StandardText. Some of the methods below are also called within methods in ExtUtils::ModuleMaker::Interactive.</p>
<p>Subclassers: At ExtUtils::ModuleMaker's current state of development, it is recommended that you <i>not</i> subclass these methods but instead focus your efforts on subclassing the methods in ExtUtils::ModuleMaker::StandardText. The latter package's methods focus more closely on the structure and content of the files built by ExtUtils::ModuleMaker.</p>
<p>Happy subclassing!</p> <h2>METHODS</h2> <h3>Methods Called within &quot;new()&quot;</h3>
<p><i></i><i>&quot;set_author_composite&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;set_author_composite() within new() and
              Interactive::Main_Menu()
  Purpose   : Sets $self key COMPOSITE by composing it from $self keys AUTHOR,
              CPANID, ORGANIZATION, EMAIL and WEBSITE
  Returns   : n/a
  Argument  : n/a
  Comment   :
</pre>
<p><i></i><i>&quot;set_file_composite&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;set_file_composite() within new()
  Purpose   : Sets $self key COMPOSITE by composing it from $self key NAME
  Returns   : n/a
  Argument  : n/a
  Comment   :
</pre>
<p><i></i><i>&quot;set_dates()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;set_dates() within new()
  Purpose   : Sets 3 keys in $self:  year, timestamp and COPYRIGHT_YEAR
  Returns   : n/a
  Argument  : n/a
  Comment   :
</pre>
<p><i></i><i>&quot;validate_values()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;validate_values() within complete_build() and 
              Interactive::Main_Menu()
  Purpose   : Verify module values are valid and complete.
  Returns   : Error message if there is a problem
  Argument  : n/a
  Throws    : Will die with a death_message if errors and not interactive.
  Comment   : References many $self keys
</pre>
<p><i></i><i>&quot;initialize_license&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;initialize_license() within new() and
              Interactive::License_Menu
  Purpose   : Gets appropriate license and, where necessary, fills in 'blanks'
              with information such as COPYRIGHT_YEAR, AUTHOR and
              ORGANIZATION; sets $self keys LICENSE and LicenseParts
  Returns   : n/a
  Argument  : n/a 
  Comment   :
</pre> <h2>SEE ALSO</h2>
<p><i>ExtUtils::ModuleMaker</i>.</p>
