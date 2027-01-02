---
title: "SWISS::BaseClass(3)"
name: "swiss-baseclass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-baseclass/"
description: "SWISS::BaseClass"
---

<p>SWISS::BaseClass</p> <h2>DESCRIPTION</h2>
<p>This class is designed to impliment many of the properties that you expect in inheritance. All the housekeeping functions are defined in this module. See the notes on use for a description of how to make use of it.</p> <h2>Functions</h2>
<dl> 
<dt>new</dt> 
<dd>Returns a new SWISS::BaseClass object.</dd> 
<dt>rebless</dt> 
<dd>Converts a base class into your class! Call as $self-&gt;rebless($class) where $self is a base class object. It returns $self, reblessed, with the correct member variables.</dd> 
<dt>initialize</dt> 
<dd>Override this in each derived class to provide class specific initialization. For example, initialize may put arrays into member variables that need them. You must provide an initialize function.</dd> 
<dt>reformat</dt> 
<dd>Some line objects are implementing &quot;lazy writing&quot;. This means that on writing an entry, they are only reformatted if they have been modified. The method reformat forces an object to be reformatted even if its content has not been modified. This may be useful e.g. to make sure the current formatting rules are applied.</dd> 
<dt>setEvidenceTags @array</dt> 
<dd>Sets the evidence tags of the object to the list passed in @array.</dd> 
<dt>addEvidenceTag string</dt> 
<dd>Adds the evidence tag to the object.</dd> 
<dt>deleteEvidenceTag string</dt> 
<dd>Deletes the evidence tag from the object.</dd> 
<dt>hasEvidenceTag string</dt> 
<dd>returns true if the object has the evidence tag.</dd> 
<dt>getEvidenceTags</dt> 
<dd>returns the array of evidence tags of the object</dd> 
<dt>Check4Clashes</dt> 
<dd>This function checks your classes member variable list for clashes with any class that it inherits from (any class that can(_containsFields) returns true on!). If it detects that in any base class that any data members have been already defined, it dies with a listing of the variables already used. <p>It stops searching a root of an inheritance hierachy when it can find no baseclasses that support _containsFields. It will find all clashes in an entire inheritance tree.</p> <p>So in the inheritance hierachy of</p>  <pre> SWISS::BaseClass -&gt; A -&gt; B -\
                             &gt; E
 SWISS::BaseClass -&gt; C -&gt; D -/
    </pre> <p>where E is the most derived class, if E contains names that clash with A members and names that clash with B members, both the A and B member clashes will be reported.</p> <p>If there were clashes with B and C, say, then again, all of the clashes would be reported.</p> </dd> 
<dt>_containsFields</dt> 
<dd>This function is responsible for comparing a classes fields with the set in the calling package. This implimentation will work for cases where all of the classes that contribute fields are derived from SWISS::BaseClass. You may wish to make your own class fit this interface, so what follows is an interface API. <p>_containsFields assumes that the first argument is the package that it is being called in. The following arguments are taken to be a list of fields which to check are not found in members of the current package.</p> <p>It should return either &quot;undef&quot; or a reference to an array of name clashes in the format &quot;package::variable&quot;. It should call it's self for each parental class that supports this function.</p> <p>So it would look something like <br/> _containsFields { <br/> my $class = shift; <br/> my @toCheck = @_;</p>  <pre>    foreach @toCheck {
      check that they are not in me.  If they are, add them to the list of clashes to return.
    }
    add all base class clashes to your list of clashes
    if there were name clashes return a reference to them
    otherwise return undef
  }
    </pre> </dd> 
<dt>equal</dt> 
<dd>If two objects are equal, it returns true. <p>Warning: This funktion compares two objects using a simple dump in Perl format, see Data::Dumper module. The comparison also takes private variables into account. Therefore: If the method 'equal' returns true, the objects are guaranteed to be equal, but it might return false although the two objects are equal in they public attributes.</p> </dd> 
<dt>copy</dt> 
<dd>Returns a &quot;deep copy&quot; of the object.</dd>
</dl> <h2>A skeletal derived class</h2>
<pre> package myDerived;
 use vars qw ( @ISA %fields );
 BEGIN {
    @ISA = ('SWISS::BaseClass');
    %fields = (
               'i' =&gt; 1,
               'hash' =&gt; undef
               );
    myDerived-&gt;check4Clashes();
 }
 sub new {
    print &quot;myDerived::new(@_)\n&quot;;
    my $class = shift;
    my $self = new SWISS::BaseClass;
    
    $self-&gt;rebless ($class);
    
    return $self;
 }
 sub initialize {
    my $self = shift;
    $self-&gt;{'hash'} = {};
 }
</pre>
<p>A class derived from myDerived would just substitute the name myDerived for SWISS::BaseClass. Hey presto - all sorted!</p>
