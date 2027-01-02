---
title: "Coy(3)"
name: "coy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coy/"
description: "Coy"
---

<pre>    Coy - like Carp only prettier
</pre> <h2>SYNOPSIS</h2>
<pre><code>    # In your application:
    # ====================
            use Coy;
            warn "There seems to be a problem";
            die "Looks like it might be fatal";
    # You can add vocab in the $HOME/.coyrc file:
    # ===========================================
            
            noun RESET; # REMOVE EXISTING noun VOCAB
                        # WORKS FOR OTHER SPECIFIERS TOO
            noun {
                        wookie =&gt;
                        {
                                category =&gt; [ Sentient ],
                                sound    =&gt; [ "roars", "grunts", "bellows" ],
                                act      =&gt;
                                {
                                        sits   =&gt; { location =&gt; Arborial },
                                        fights =&gt; { minimum =&gt; 2,
                                                    association =&gt; "argument",
                                                  },
                                },
                        },
                 };
            category {
                        Sentient =&gt;
                        {
                                act =&gt;
                                {
                                        quarrels =&gt;
                                        {
                                                associations =&gt; "argument",
                                                location =&gt; Terrestrial,
                                                minimum =&gt; 2,
                                                synonyms =&gt; [qw(bickers argues)],
                                        },
                                        laughs =&gt;
                                        {
                                                associations =&gt; "happy",
                                                location =&gt; Terrestrial,
                                                non_adjectival =&gt; 1,
                                        },
                                },
                        }
                     };
            personage "R2D2";
            personage "Darth Vader";
            place "Mos Eisley";
            place "the Death Star"; 
            tree "Alderaan mangrove";
            fruit_tree "Wookie-oak";
    # You can also select a different syllable counter via .coyrc
    # ===========================================================
            
            use Lingua::EN::Syllables::syllable;
            syllable_counter  "Lingua::EN::Syllables::syllable";
    # or
            use Lingua::EN::Syllables::syllable;
            syllable_counter  \&amp;Lingua::EN::Syllables::syllable;
    # or
            syllable_counter  sub { return 1 };  # FAST BUT INACCURATE</code></pre><h2>DESCRIPTION</h2>
<pre>        Error messages 
        strewn across my terminal. 
        A vein starts to throb. 
        Their reproof adds the 
        injury of insult to 
        the shame of failure. 
        When a program dies 
        what you need is a moment 
        of serenity. 
        The Coy.pm 
        module brings tranquillity 
        to your debugging. 
        The module alters 
        the behaviour of C&lt;die&gt; and 
        C&lt;warn&gt; (and C&lt;croak&gt; and C&lt;carp&gt;). 
        It also provides 
        C&lt;transcend&gt; and C&lt;enlighten&gt; -- two 
        Zen alternatives. 
        Like Carp.pm, 
        Coy reports errors from the 
        caller's point-of-view. 
        But it prefaces 
        the bad news of failure with 
        a soothing haiku. 
        The haiku are not 
        &quot;canned&quot;, but are generated 
        freshly every time. 
        Once the haiku is 
        complete, it's prepended to 
        the error message. 
        Execution of 
        the original call to
        C&lt;die&gt; or C&lt;warn&gt; resumes. 
        Haiku and error
        message strew across my screen. 
        A smile starts to form.
</pre> <h2>EXTENDING THE VOCABULARY</h2>
<pre>        Any code placed in
        &quot;$ENV{HOME}/.coyrc&quot;
        runs at compile-time.
        You can use that file
        to extend Coy.pm's
        vocabulary.
        The &quot;SYNOPSIS&quot; at
        the start of this POD shows how
        you might set it up.
        (Eventually
         this section will detail the
         full mechanism.)
</pre> <h2>CHANGING THE SYLLABLE COUNTER</h2>
<pre>        Real haiku often &lt;BR&gt;
        have imperfect syllable&lt;BR&gt;
        counts.
        The deficiencies of&lt;BR&gt;
        Coy's inbuilt counter are thus&lt;BR&gt;
        artistic virtues.
        But some connoisseurs&lt;BR&gt;
        demand their syllable counts&lt;BR&gt;
        be always exact.
        So if you don't like&lt;BR&gt;
        the syllable counter, Coy&lt;BR&gt;
        let's you replace it.
        Coy provides a sub
        called C&lt;syllable_counter&gt; for
        that very purpose.
        It is passed a sub
        reference. That sub is then used
        to count syllables.
        You can also pass
        the sub's I&lt;name&gt; (that is, pass a
        symbolic reference).
        The new counter sub
        should take a string and return
        its syllable count.
        C&lt;syllable_counter&gt;
        can be called from your code, or
        from .coyrc.
</pre> <h2>BUGS AND LIMITATIONS</h2>
<pre>        In its current form, 
        the module has four problems 
        and limitations:
        * Vocabulary: 
          The list of nouns and verbs is 
          too small at present.
          This limits the range 
          of topics that the haiku 
          produced can cover. 
          That in turn leads to 
          tell-tale repetition (which 
          fails the Turing test). 
          Extending the range 
          of words Coy.pm can 
          use is no problem 
  
          (though finding the time 
          and the creativity 
          required may be :-).
          Users of Coy are
          encouraged to add their own
          vocabulary.
          (See the &quot;SYNOPSIS&quot;,
           and also &quot;EXTENDING THE
           VOCABULARY&quot;).
        
        
        * Associations: 
          The vocabulary has 
          too few topic links.
          Hence it's often not 
          able to find relevant 
          words for a message. 
          This leads to haiku 
          utterly unrelated 
          to the error text. 
  
          Again, there is no 
          technical difficulty 
          in adding more links: 
  
          Defining enough 
          associations isn't 
          hard, just tedious.
          User-specified
          vocabularies can solve
          this problem as well.
         
        
        * Limited grammar: 
          The number of syntactic 
          templates is too small.
  
          This leads to haiku 
          that are (structurally, at 
          least) monotonous. 
  
          Yet again, this needs 
          no technical solution, 
          just time and effort. 
  
          Of course, such enhanced 
          templates might require richer 
          vocabulary. 
  
          For example, verb 
          predicates would need extra 
          database structure: 
  
          Each verb entry would 
          have to be extended with 
          links to object nouns.
         
        
        * Syllable counting: 
          This is perhaps the major 
          problem at present.
  
          The algorithmic 
          syllable counter is still 
          being developed. 
    
          It is currently 
          around 96% 
          accurate (per word). 
  
          This means that correct 
          syllable counts for haiku 
          can't be guaranteed. 
  
          Syllable counts for 
          single words are correct to 
          plus-or-minus 1. 
    
          In a multi-word 
          haiku these errors cancel 
          out in most cases. 
  
          Thus, the haiku tend 
          to be correct within one 
          or two syllables. 
  
          As the syllable 
          counter slowly improves, this 
          problem will abate.
          Alteratively,
          you can choose to use your own
          syllable counter.
  
          (See above in the
           section titled &quot;CHANGING THE
           SYLLABLE COUNTER&quot;.)
</pre> <h2>AUTHOR</h2>
<pre>        The Coy.pm
        module was developed by
        Damian Conway.
</pre> <h2>COPYRIGHT</h2>
<pre>        Copyright (c) 1998-2000, Damian Conway. All Rights Reserved.
      This module is free software. It may be used, redistributed
      and/or modified under the terms of the Perl Artistic License
           (see http://www.perl.com/perl/misc/Artistic.html)
</pre>
