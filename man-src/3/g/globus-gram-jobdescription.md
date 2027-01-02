---
title: "Globus::GRAM::JobDescription(3)"
name: "globus-gram-jobdescription"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus-gram-jobdescription/"
description: "Globus::GRAM::JobDescription – GRAM Job Description Globus::GRAM::DefaultHandlingJobDescription - GRAM Job Description with relative path handling"
---

<p>Globus::GRAM::JobDescription – GRAM Job Description Globus::GRAM::DefaultHandlingJobDescription - GRAM Job Description with relative path handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use Globus::GRAM::JobDescription;
    $hash = { executable =&gt; [ '/bin/echo' ], arguments =&gt; [ 'hello' ] };
    $description = new Globus::GRAM::JobDescription($filename);
    $description = new Globus::GRAM::JobDescription($hash);
    $executable = $description-&gt;executable();
    $description-&gt;add($new_attribute, $new_value);
    $description-&gt;save();
    $description-&gt;save($filename);
    $description-&gt;print_recursive($file_handle);</code></pre><h2>DESCRIPTION</h2>
<p>This object contains the parameters of a job request in a simple object wrapper. The object may be queried to determine the value of any RSL parameter, may be updated with new parameters, and may be saved in the filesystem for later use.</p> <h3>Methods</h3>
<dl> 
<dt>new Globus::GRAM::JobDescription(<i></i><i>$filename</i><i></i>)</dt> 
<dd>A JobDescription is constructed from a file consisting of a Perl hash of parameter =&gt; array mappings. Every value in the Job Description is stored internally as an array, even single literals, similar to the way an RSL tree is parsed in C. An example of such a file is  <pre>    $description =
    {
        executable  =&gt; [ '/bin/echo' ], 
        arguments   =&gt; [ 'hello', 'world' ],
        environment =&gt; [
                           [
                               'GLOBUS_GRAM_JOB_CONTACT',
                               'https://globus.org:1234/2345/4332'
                           ]
                       ]
    };
    </pre> <p>which corresponds to the rsl fragment</p>  <pre>    &amp;(executable  = /bin/echo)
     (arguments   = hello world)
     (environment =
         (GLOBUS_GRAM_JOB_CONTACT 'https://globus.org:1234/2345/4332')
     )
    </pre> <p>When the library_path RSL attribute is specified, this object modifies the environment RSL attribute value to append its value to any system specific variables.</p> </dd> 
<dt>$description-&gt;<i>add</i>('name', <i></i><i>$value</i><i></i>);</dt> 
<dd>Add a parameter to a job description. The parameter will be normalized internally so that the access methods described below will work with this new parameter. As an example,  <pre>    $description-&gt;add('new_attribute', $new_value)
    </pre> <p>will create a new attribute in the JobDescription, which can be accessed by calling the <i></i><i>$description</i><i>-</i>new_attribute&gt;() method.</p> </dd> 
<dt><i></i><i>$value</i><i></i> $description-&gt;<i>get</i>('name');</dt> 
<dd>Get a parameter from a job description. As an example,  <pre>    $description-&gt;get('attribute')
    </pre> <p>will return the appropriate attribute in the JobDescription by name.</p> </dd> 
<dt>$description-&gt;<i>save</i>([$filename])</dt> 
<dd>Save the JobDescription, including any added parameters, to the file named by $filename if present, or replacing the file used in constructing the object.</dd> 
<dt>$description-&gt;<i>print_recursive</i>($file_handle)</dt> 
<dd>Write the value of the job description object to the file handle specified in the argument list.</dd> 
<dt>$description-&gt;<i>parameter</i>()</dt> 
<dd>For any parameter defined in the JobDescription can be accessed by calling the method named by the parameter. The method names are automatically created when the JobDescription is created, and may be invoked with arbitrary SillyCaps or underscores. That is, the parameter gram_myjob may be accessed by the GramMyJob, grammyjob, or gram_my_job method names (and others). <p>If the attributes does not in this object, then undef will be returned.</p> <p>In a list context, this returns the list of values associated with an attribute.</p> <p>In a scalar context, if the attribute's value consist of a single literal, then that literal will be returned, otherwise undef will be returned.</p> <p>For example, from a JobDescription called $d constructed from a description file containing</p>  <pre>    {
        executable =&gt; [ '/bin/echo' ],
        arguments  =&gt; [ 'hello', 'world' ]
    }
    </pre> <p>The following will hold:</p>  <pre>    $executable = $d-&gt;executable()    # '/bin/echo'
    $arguments = $d-&gt;arguments()      # undef
    @executable = $d-&gt;executable()    # ('/bin/echo')
    @arguments = $d-&gt;arguments()      # ('hello', 'world')
    $not_present = $d-&gt;not_present()  # undef
    @not_present = $d-&gt;not_present()  # ()
    </pre> <p>To test for existence of a value:</p>  <pre>    @not_present = $d-&gt;not_present()
    print &quot;Not defined\n&quot; if(!defined($not_present[0]));
    </pre> </dd>
</dl>
