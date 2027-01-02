---
title: "Doxygen::Filter::Perl(3)"
name: "doxygen-filter-perl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doxygen-filter-perl/"
description: "Doxygen::Filter::Perl – A perl code pre-filter for Doxygen"
---

<p>Doxygen::Filter::Perl – A perl code pre-filter for Doxygen</p> <h2>DESCRIPTION</h2>
<p>The Doxygen::Filter::Perl module is designed to provide support for documenting perl scripts and modules to be used with the Doxygen engine. We plan on supporting most Doxygen style comments and POD (plain old documentation) style comments. The Doxgyen style comment blocks for methods/functions can be inside or outside the method/function. Doxygen::Filter::Perl is hosted at http://perldoxygen.sourceforge.net/</p> <h2>USAGE</h2>
<p>Install Doxygen::Filter::Perl via CPAN or from source. If you install from source then do:</p>

<pre>    perl Makefile.PL
    make
    make install
</pre>
<p>Make sure that the doxygen-filter-perl script was copied from this project into your path somewhere and that it has RX permissions. Example:</p>

<pre>    /usr/local/bin/doxygen-filter-perl
</pre>
<p>Copy over the Doxyfile file from this project into the root directory of your project so that it is at the same level as your lib directory. This file will have all of the presets needed for documenting Perl code. You can edit this file with the doxywizard tool if you so desire or if you need to change the lib directory location or the output location (the default output is ./doc). Please see the Doxygen manual for information on how to configure the Doxyfile via a text editor or with the doxywizard tool. Example:</p>

<pre>    /home/jordan/workspace/PerlDoxygen/trunk/Doxyfile
    /home/jordan/workspace/PerlDoxygen/trunk/lib/Doxygen/Filter/Perl.pm
</pre>
<p>Once you have done this you can simply run the following from the root of your project to document your Perl scripts or methods. Example:</p>

<pre>    /home/jordan/workspace/PerlDoxygen/trunk/&gt; doxygen Doxyfile
</pre>
<p>All of your documentation will be in the ./doc/html/ directory inside of your project root.</p> <h2>DOXYGEN SUPPORT</h2>
<p>The following Doxygen style comment is the preferred block style, though others are supported and are listed below:</p>

<pre>    #** 
    # ........
    #*
</pre>
<p>You can also start comment blocks with &quot;##&quot; and end comment blocks with a blank line or real code, this allows you to place comments right next to the subroutines that they refer to if you wish. A comment block must have continuous &quot;#&quot; comment markers as a blank line can be used as a termination mark for the doxygen comment block.</p>
<p>In other languages the Doxygen @fn structural indicator is used to document subroutines/functions/methods and the parsing engine figures out what is what. In Perl that is a lot harder to do so I have added a `@method` and `@function` structural indicator so that they can be documented separately.</p> <h3>Supported Structural Indicators</h3>
<pre>    #** @file [filename]
    # ........
    #* 
    
    #** @class [class name (ex. Doxygen::Filter::Perl)]
    # ........
    #* 
    
    #** @method or @function [public|protected|private] [method-name] (parameters)
    # ........
    #* 
    #** @attr or @var [public|protected|private] [type] {$%@}[attribute-name] [brief description]
    # ........
    #*
    
    #** @section [section-name] [section-title]
    # ........
    #* 
    
    #** @brief [notes]
    # ........
    #*
</pre> <h3>Support Style Options and Section Indicators</h3>
<p>All doxygen style options and section indicators are supported inside the structural indicators that we currently support.</p> <h3>Documenting Subroutines/Functions/Methods</h3>
<p>The Doxygen style comment blocks that describe a function or method can exist before, after, or inside the subroutine that it is describing. Examples are listed below. It is also important to note that you can leave the public/private out and the filter will guess based on the subroutine name. The normal convention in other languages like C is to have the function/method start with an &quot;_&quot; if it is private/protected. We do the same thing here even though there is really no such thing in Perl. The whole reason for this is to help users of the code know what functions they should call directly and which they should not. The generic documentation blocks for functions and methods look like:</p>

<pre>    #** @function [public|protected|private] [return-type] function-name (parameters)
    # @brief A brief description of the function
    #
    # A detailed description of the function
    # @params value [required|optional] [details]
    # @retval value [details]
    # ....
    #*
    #** @method [public|protected|private] [return-type] method-name (parameters)
    # @brief A brief description of the method
    #
    # A detailed description of the method
    # @params value [required|optional] [details]
    # @retval value [details]
    # ....
    #*
</pre>
<p>The parameters would normally be something like $foo, @bar, or %foobar. I have also added support for scalar, array, and hash references and those would be documented as $$foo, @$bar, %$foobar. An example would look this:</p>

<pre>    #** @method public ProcessDataValues ($$sFile, %$hDataValues)
</pre> <h3>Function / Method Example</h3>
<pre>    sub test1
    {
        #** @method public test1 ($value)
        # ....
        #*        
    }
    #** @method public test2 ($value)
    # ....
    #*    
    sub test2
    {
  
    }
</pre> <h2>DATA STRUCTURE</h2>
<pre>    $self-&gt;{'_hData'}-&gt;{'filename'}-&gt;{'fullpath'}   = string
    $self-&gt;{'_hData'}-&gt;{'filename'}-&gt;{'shortname'}  = string
    $self-&gt;{'_hData'}-&gt;{'filename'}-&gt;{'version'}    = string
    $self-&gt;{'_hData'}-&gt;{'filename'}-&gt;{'details'}    = string
    $self-&gt;{'_hData'}-&gt;{'includes'}                 = array
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{'classorder'}                = array
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutineorder'} = array
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'attributeorder'}  = array
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'details'}         = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'comments'}        = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'type'}        = string (method / function)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'returntype'}  = string (return type)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'state'}       = string (public / private)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'parameters'}  = string (method / function parameters)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'prototype'}   = string (method / function prototype parameters)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'code'}        = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'length'}      = integer
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'details'}     = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'subroutines'}-&gt;{$method}-&gt;{'comments'}    = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'attributes'}-&gt;{$variable}-&gt;{'state'}      = string (public / private)
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'attributes'}-&gt;{$variable}-&gt;{'modifiers'}  = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'attributes'}-&gt;{$variable}-&gt;{'comments'}   = string
    $self-&gt;{'_hData'}-&gt;{'class'}-&gt;{$class}-&gt;{'attributes'}-&gt;{$variable}-&gt;{'details'}    = string
</pre> <h2>AUTHOR</h2>
<p>Bret Jordan &lt;jordan at open1x littledot org&gt; or &lt;jordan2175 at gmail littledot com&gt;</p> <h2>LICENSE</h2>
<p>Doxygen::Filter::Perl is licensed with an Apache 2 license. See the LICENSE file for more details.</p>
