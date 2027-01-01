---
title: "classads(1)"
name: "classads"
section: "1"
letter: "c"
url: "/docs/linux/man/1-classads/"
description: "classads – HTCondor Manual"
---

<p>classads – HTCondor Manual</p>

<p>ClassAds are a flexible mechanism for representing the characteristics and constraints of machines and jobs in the HTCondor system. ClassAds are used extensively in the HTCondor system to represent jobs, resources, submitters and other HTCondor daemons. An understanding of this mechanism is required to harness the full flexibility of the HTCondor system.</p>
<p>A ClassAd is a set of uniquely named expressions. Each named expression is called an attribute. The following shows ten attributes, a portion of an example ClassAd.</p> 
<pre>MyType       = &quot;Machine&quot;
TargetType   = &quot;Job&quot;
Machine      = &quot;froth.cs.wisc.edu&quot;
Arch         = &quot;INTEL&quot;
OpSys        = &quot;LINUX&quot;
Disk         = 35882
Memory       = 128
KeyboardIdle = 173
LoadAvg      = 0.1000
Requirements = TARGET.Owner==&quot;smith&quot; || LoadAvg&lt;=0.3 &amp;&amp; KeyboardIdle&gt;15*60
</pre>
<p>ClassAd expressions look very much like expressions in C, and are composed of literals and attribute references composed with operators and functions. The difference between ClassAd expressions and C expressions arise from the fact that ClassAd expressions operate in a much more dynamic environment. For example, an expression from a machine's ClassAd may refer to an attribute in a job's ClassAd, such as TARGET.Owner in the above example. The value and type of the attribute is not known until the expression is evaluated in an environment which pairs a specific job ClassAd with the machine ClassAd.</p>
<p>ClassAd expressions handle these uncertainties by defining all operators to be total operators, which means that they have well defined behavior regardless of supplied operands. This functionality is provided through two distinguished values, <b>UNDEFINED</b> and <b>ERROR</b>, and defining all operators so that they can operate on all possible values in the ClassAd system. For example, the multiplication operator which usually only operates on numbers, has a well defined behavior if supplied with values which are not meaningful to multiply. Thus, the expression 10 * &quot;A string&quot; evaluates to the value <b>ERROR</b>. Most operators are strict with respect to <b>ERROR</b>, which means that they evaluate to <b>ERROR</b> if any of their operands are <b>ERROR</b>. Similarly, most operators are strict with respect to <b>UNDEFINED</b>.</p> <h2>CLASSADS: OLD AND NEW</h2>
<p>ClassAds have existed for quite some time in two forms: Old and New. Old ClassAds were the original form and were used in HTCondor until HTCondor version 7.5.0. They were heavily tied to the HTCondor development libraries. New ClassAds added new features and were designed as a stand-alone library that could be used apart from HTCondor.</p>
<p>In HTCondor version 7.5.1, HTCondor switched to using the New ClassAd library for all use of ClassAds within HTCondor. The library is placed into a compatibility mode so that HTCondor 7.5.1 is still able to exchange ClassAds with older versions of HTCondor.</p>
<p>All user interaction with tools (such as condor_q) as well as output of tools is still compatible with Old ClassAds. Before HTCondor version 7.5.1, New ClassAds were used only in the Job Router. There are some syntax and behavior differences between Old and New ClassAds, all of which should remain invisible to users of HTCondor.</p>
<p>A complete description of New ClassAds can be found at &lt;http://htcondor.org/classad/classad.html&gt;, and in the ClassAd Language Reference Manual found on that web page.</p>
<p>Some of the features of New ClassAds that are not in Old ClassAds are lists, nested ClassAds, time values, and matching groups of ClassAds. HTCondor has avoided using these features, as using them makes it difficult to interact with older versions of HTCondor. But, users can start using them if they do not need to interact with versions of HTCondor older than 7.5.1.</p>
<p>The syntax varies slightly between Old and New ClassAds. Here is an example ClassAd presented in both forms. The Old form:</p> 
<pre>Foo = 3
Bar = &quot;ab\&quot;cd\ef&quot;
Moo = Foo =!= Undefined
</pre>
<p>The New form:</p> 
<pre>[
Foo = 3;
Bar = &quot;ab\&quot;cd\\ef&quot;;
Moo = Foo isnt Undefined;
]
</pre>
<p>HTCondor will convert to and from Old ClassAd syntax as needed.</p> <h3>New ClassAd Attribute References</h3>
<p>Expressions often refer to ClassAd attributes. These attribute references work differently in Old ClassAds as compared with New ClassAds. In New ClassAds, an unscoped reference is looked for only in the local ClassAd. An unscoped reference is an attribute that does not have a <b>MY.</b> or <b>TARGET.</b> prefix. The local ClassAd may be described by an example. Matchmaking uses two ClassAds: the job ClassAd and the machine ClassAd. The job ClassAd is evaluated to see if it is a match for the machine ClassAd. The job ClassAd is the local ClassAd. Therefore, in the <b>Requirements</b> attribute of the job ClassAd, any attribute without the prefix <b>TARGET.</b> is looked up only in the job ClassAd. With New ClassAd evaluation, the use of the prefix <b>MY.</b> is eliminated, as an unscoped reference can only refer to the local ClassAd.</p>
<p>The <b>MY.</b> and <b>TARGET.</b> scoping prefixes only apply when evaluating an expression within the context of two ClassAds. Two examples that exemplify this are matchmaking and machine policy evaluation. When evaluating an expression within the context of a single ClassAd, <b>MY.</b> and <b>TARGET.</b> are not defined. Using them within the context of a single ClassAd will result in a value of <b>Undefined</b>. Two examples that exemplify evaluating an expression within the context of a single ClassAd are during user job policy evaluation, and with the <b>-constraint</b> option to command-line tools.</p>
<p>New ClassAds have no CurrentTime &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#CurrentTime&quot;&gt; attribute. If needed, use the time() function instead. In order to mimic Old ClassAd semantics in current versions of HTCondor, all ClassAds have an implicit CurrentTime &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#CurrentTime&quot;&gt; attribute, with a value of time().</p>
<p>In current versions of HTCondor, New ClassAds will mimic the evaluation behavior of Old ClassAds. No configuration variables or submit description file contents should need to be changed. To eliminate this behavior and use only the semantics of New ClassAds, set the configuration variable STRICT_CLASSAD_EVALUATION &lt;href=&quot;../admin-manual/configuration/global.html#STRICT_CLASSAD_EVALUATION&quot;&gt; to <b>True</b>. This permits testing expressions to see if any adjustment is required, before a future version of HTCondor potentially makes New ClassAds evaluation behavior the default or the only option.</p> <h2>CLASSAD SYNTAX</h2>

<p>ClassAd expressions are formed by composing literals, attribute references and other sub-expressions with operators and functions.</p> <h3>Composing Literals</h3>
<p>Literals in the ClassAd language may be of integer, real, string, undefined or error types. The syntax of these literals is as follows:</p> <dl> 
<dt><b>Integer</b></dt> 
<dd>A sequence of continuous digits (i.e., [0-9]). Additionally, the keywords TRUE and FALSE (case insensitive) are syntactic representations of the integers 1 and 0 respectively.</dd> 
<dt><b>Real</b></dt> 
<dd>Two sequences of continuous digits separated by a period (i.e., [0-9]+.[0-9]+).</dd> 
<dt><b>String</b></dt> 
<dd>A double quote character, followed by a list of characters terminated by a double quote character. A backslash character inside the string causes the following character to be considered as part of the string, irrespective of what that character is.</dd> 
<dt><b>Undefined</b></dt> 
<dd>The keyword <b>UNDEFINED</b> (case insensitive) represents the <b>UNDEFINED</b> value.</dd> 
<dt><b>Error</b></dt> 
<dd>The keyword <b>ERROR</b> (case insensitive) represents the <b>ERROR</b> value.</dd>
</dl>
<h3>Attributes</h3>

<p>Every expression in a ClassAd is named by an attribute name. Together, the (name,expression) pair is called an attribute. An attribute may be referred to in other expressions through its attribute name.</p>
<p>Attribute names are sequences of alphabetic characters, digits and underscores, and may not begin with a digit. All characters in the name are significant, but case is not significant. Thus, Memory, memory and MeMoRy all refer to the same attribute.</p>
<p>An attribute reference consists of the name of the attribute being referenced, and an optional scope resolution prefix. The prefixes that may be used are <b>MY.</b> and <b>TARGET.</b>. The case used for these prefixes is not significant. The semantics of supplying a prefix are discussed in classads/classad-mechanism:classad evaluation semantics.</p> <h3>Expression Operators</h3>

<p>The operators that may be used in ClassAd expressions are similar to those available in C. The available operators and their relative precedence are shown in the following table, from highest to lowest:</p> <h3>Operator Precedence (highest to lowest)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Precedence</td> <td style="border-right-style: solid;">Operators</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1 (highest)</td> <td style="border-right-style: solid;"><b>-</b></td> <td>Unary negation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;"><b>*</b> <b>/</b> <b>%</b></td> <td>Multiplication, division, modulo</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;"><b>+</b> <b>-</b></td> <td>Addition, subtraction</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td style="border-right-style: solid;"><b>&lt;</b> <b>&lt;=</b> <b>&gt;=</b> <b>&gt;</b></td> <td>Comparison</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td style="border-right-style: solid;"><b>==</b> <b>!=</b> <b>=?=</b> <b>is</b> <b>=!=</b> <b>isnt</b></td> <td>Equality and identity comparison</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td style="border-right-style: solid;"><b>&amp;&amp;</b></td> <td>Logical AND</td> </tr> <tr> <td style="border-right-style: solid;">7 (lowest)</td> <td style="border-right-style: solid;"><b>||</b></td> <td>Logical OR</td> </tr>
</table>
<p>The <b>=?=</b>, <b>is</b>, <b>=!=</b>, and <b>isnt</b> operators are discussed in classads/classad-mechanism:classad evaluation semantics.</p> <h2>CLASSAD EVALUATION SEMANTICS</h2>
<p>The ClassAd mechanism's primary purpose is for matching entities that supply constraints on candidate matches. The mechanism is therefore defined to carry out expression evaluations in the context of two ClassAds that are testing each other for a potential match. For example, the <i>condor_negotiator</i> evaluates the <b>Requirements</b> expressions of machine and job ClassAds to test if they can be matched. The semantics of evaluating such constraints is defined below.</p> <h3>Evaluating Literals</h3>
<p>Literals are self-evaluating, Thus, integer, string, real, undefined and error values evaluate to themselves.</p> <h3>Attribute References</h3>

<p>Since the expression evaluation is being carried out in the context of two ClassAds, there is a potential for name space ambiguities. The following rules define the semantics of attribute references made by ClassAd A that is being evaluated in a context with another ClassAd B:</p> <dl> 
<dt>1.</dt> 
<dd>If the reference is prefixed by a scope resolution prefix,</dd>
</dl> <ul> <li>If the prefix is <b>MY.</b>, the attribute is looked up in ClassAd A. If the named attribute does not exist in A, the value of the reference is <b>UNDEFINED</b>. Otherwise, the value of the reference is the value of the expression bound to the attribute name.</li> <li>Similarly, if the prefix is <b>TARGET.</b>, the attribute is looked up in ClassAd B. If the named attribute does not exist in B, the value of the reference is <b>UNDEFINED</b>. Otherwise, the value of the reference is the value of the expression bound to the attribute name.</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>If the reference is not prefixed by a scope resolution prefix,</dd>
</dl> <ul> <li>If the attribute is defined in A, the value of the reference is the value of the expression bound to the attribute name in A.</li> <li>Otherwise, if the attribute is defined in B, the value of the reference is the value of the expression bound to the attribute name in B.</li> <li>Otherwise, if the attribute is defined in the ClassAd environment, the value from the environment is returned. This is a special environment, to be distinguished from the Unix environment. Currently, the only attribute of the environment is CurrentTime &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#CurrentTime&quot;&gt;, which evaluates to the integer value returned by the system call <b><a href="/docs/linux/man/2-time/">time</a>(2)</b>.</li> <li>Otherwise, the value of the reference is <b>UNDEFINED</b>.</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Finally, if the reference refers to an expression that is itself in the process of being evaluated, there is a circular dependency in the evaluation. The value of the reference is <b>ERROR</b>.</dd>
</dl><h3>ClassAd Operators</h3>

<p>All operators in the ClassAd language are total, and thus have well defined behavior regardless of the supplied operands. Furthermore, most operators are strict with respect to <b>ERROR</b> and <b>UNDEFINED</b>, and thus evaluate to <b>ERROR</b> or <b>UNDEFINED</b> if either of their operands have these exceptional values.</p> <dl> 
<dt>•</dt> 
<dd><b>Arithmetic operators:</b></dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The operators <b>\*</b>, <b>/</b>, <b>+</b> and <b>-</b> operate arithmetically only on integers and reals.</dd> 
<dt>2.</dt> 
<dd>Arithmetic is carried out in the same type as both operands, and type promotions from integers to reals are performed if one operand is an integer and the other real.</dd> 
<dt>3.</dt> 
<dd>The operators are strict with respect to both <b>UNDEFINED</b> and <b>ERROR</b>.</dd> 
<dt>4.</dt> 
<dd>If either operand is not a numerical type, the value of the operation is <b>ERROR</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Comparison operators:</b></dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The comparison operators <b>==</b>, <b>!=</b>, <b>&lt;=</b>, <b>&lt;</b>, <b>&gt;=</b> and <b>&gt;</b> operate on integers, reals and strings.</dd> 
<dt>2.</dt> 
<dd>String comparisons are case insensitive for most operators. The only exceptions are the operators <b>=?=</b> and <b>=!=</b>, which do case sensitive comparisons assuming both sides are strings.</dd> 
<dt>3.</dt> 
<dd>Comparisons are carried out in the same type as both operands, and type promotions from integers to reals are performed if one operand is a real, and the other an integer. Strings may not be converted to any other type, so comparing a string and an integer or a string and a real results in <b>ERROR</b>.</dd> 
<dt>4.</dt> 
<dd>The operators <b>==</b>, <b>!=</b>, <b>&lt;=</b>, <b>&lt;</b>, <b>&gt;=</b>, and <b>&gt;</b> are strict with respect to both <b>UNDEFINED</b> and <b>ERROR</b>.</dd> 
<dt>5.</dt> 
<dd>In addition, the operators <b>=?=</b>, <b>is</b>, <b>=!=</b>, and <b>isnt</b> behave similar to <b>==</b> and !=, but are not strict. Semantically, the <b>=?=</b> and is test if their operands are &quot;identical,&quot; i.e., have the same type and the same value. For example, <b>10 == UNDEFINED</b> and <b>UNDEFINED == UNDEFINED</b> both evaluate to <b>UNDEFINED</b>, but <b>10 =?= UNDEFINED</b> and <b>UNDEFINED</b> is <b>UNDEFINED</b> evaluate to <b>FALSE</b> and <b>TRUE</b> respectively. The <b>=!=</b> and <b>isnt</b> operators test for the &quot;is not identical to&quot; condition. <p><b>=?=</b> and <b>is</b> have the same behavior as each other. And <b>isnt</b> and <b>=!=</b> behave the same as each other. The ClassAd unparser will always use <b>=?=</b> in preference to <b>is</b> and <b>=!=</b> in preference to <b>isnt</b> when printing out ClassAds.</p> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Logical operators:</b></dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The logical operators <b>&amp;&amp;</b> and <b>||</b> operate on integers and reals. The zero value of these types are considered <b>FALSE</b> and non-zero values <b>TRUE</b>.</dd> 
<dt>2.</dt> 
<dd>The operators are not strict, and exploit the &quot;don't care&quot; properties of the operators to squash <b>UNDEFINED</b> and <b>ERROR</b> values when possible. For example, UNDEFINED &amp;&amp; FALSE evaluates to <b>FALSE</b>, but <b>UNDEFINED || FALSE</b> evaluates to <b>UNDEFINED</b>.</dd> 
<dt>3.</dt> 
<dd>Any string operand is equivalent to an <b>ERROR</b> operand for a logical operator. In other words, <b>TRUE &amp;&amp; &quot;foobar&quot;</b> evaluates to <b>ERROR</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>The Ternary operator:</b></dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The Ternary operator (<b>expr1 ? expr2 : expr3</b>) operate with expressions. If all three expressions are given, the operation is strict.</dd> 
<dt>2.</dt> 
<dd>However, if the middle expression is missing, eg. <b>expr1 ?:</b> <b>expr3</b>, then, when expr1 is defined, that defined value is returned. Otherwise, when expr1 evaluated to <b>UNDEFINED</b>, the value of expr3 is evaluated and returned. This can be a convenient shortcut for writing what would otherwise be a much longer classad expression.</dd>
</dl>
<h3>Expression Examples</h3>

<p>The <b>=?=</b> operator is similar to the <b>==</b> operator. It checks if the left hand side operand is identical in both type and value to the right hand side operand, returning <b>TRUE</b> when they are identical.</p>
<p><b>Caution:</b></p> <p>For strings, the comparison is case-insensitive with the <b>==</b> operator and case-sensitive with the <b>=?=</b> operator. A key point in understanding is that the <b>=?=</b> operator only produces evaluation results of <b>TRUE</b> and <b>FALSE</b>, where the <b>==</b> operator may produce evaluation results <b>TRUE</b>, <b>FALSE</b>, <b>UNDEFINED</b>, or <b>ERROR</b>.</p><p>Table 4.1 presents examples that define the outcome of the <b>==</b> operator. Table 4.2 presents examples that define the outcome of the <b>=?=</b> operator.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>expression</b></td> <td><b>evaluated result</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 == 10)</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 == 5)</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 == &quot;ABC&quot;)</b></td> <td><b>ERROR</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&quot;ABC&quot; == &quot;abc&quot;</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 == UNDEFINED)</b></td> <td><b>UNDEFINED</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>(UNDEFINED == UNDEFINED)</b></td> <td><b>UNDEFINED</b></td> </tr>
</table>
<p>Table 4.1: Evaluation examples for the <b>==</b> operator</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>expression</b></td> <td><b>evaluated result</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =?= 10)</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =?= 5)</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =?= &quot;ABC&quot;)</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&quot;ABC&quot; =?= &quot;abc&quot;</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =?= UNDEFINED)</b></td> <td><b>FALSE</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>(UNDEFINED =?= UNDEFINED)</b></td> <td><b>TRUE</b></td> </tr>
</table>
<p>Table 4.2: Evaluation examples for the <b>=?=</b> operator</p>
<p>The <b>=!=</b> operator is similar to the <b>!=</b> operator. It checks if the left hand side operand is not identical in both type and value to the right hand side operand, returning <b>FALSE</b> when they are identical.</p>
<p><b>Caution:</b></p> <p>For strings, the comparison is case-insensitive with the != operator and case-sensitive with the =!= operator. A key point in understanding is that the <b>=!=</b> operator only produces evaluation results of <b>TRUE</b> and <b>FALSE</b>, where the <b>!=</b> operator may produce evaluation results <b>TRUE</b>, <b>FALSE</b>, <b>UNDEFINED</b>, or <b>ERROR</b>.</p><p>Table 4.3 presents examples that define the outcome of the <b>!=</b> operator. Table 4.4 presents examples that define the outcome of the <b>=!=</b> operator.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>expression</b></td> <td><b>evaluated result</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 != 10)</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 != 5)</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 != &quot;ABC&quot;)</b></td> <td><b>ERROR</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&quot;ABC&quot; != &quot;abc&quot;</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 != UNDEFINED)</b></td> <td><b>UNDEFINED</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>(UNDEFINED != UNDEFINED)</b></td> <td><b>UNDEFINED</b></td> </tr>
</table>
<p>Table 4.3: Evaluation examples for the <b>!=</b> operator</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>expression</b></td> <td><b>evaluated result</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =!= 10)</b></td> <td><b>FALSE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =!= 5)</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =!= &quot;ABC&quot;)</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&quot;ABC&quot; =!= &quot;abc&quot;</b></td> <td><b>TRUE</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(10 =!= UNDEFINED)</b></td> <td><b>TRUE</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>(UNDEFINED =!= UNDEFINED)</b></td> <td><b>FALSE</b></td> </tr>
</table>
<p>Table 4.4: Evaluation examples for the <b>=!=</b> operator</p> <h2>OLD CLASSADS IN THE HTCONDOR SYSTEM</h2>
<p>The simplicity and flexibility of ClassAds is heavily exploited in the HTCondor system. ClassAds are not only used to represent machines and jobs in the HTCondor pool, but also other entities that exist in the pool such as submitters of jobs and master daemons. Since arbitrary expressions may be supplied and evaluated over these ClassAds, users have a uniform and powerful mechanism to specify constraints over these ClassAds. These constraints can take the form of <b>Requirements</b> expressions in resource and job ClassAds, or queries over other ClassAds.</p> <h3>Constraints and Preferences</h3>

<p>The <b>requirements</b> and <b>rank</b> expressions within the submit description file are the mechanism by which users specify the constraints and preferences of jobs. For machines, the configuration determines both constraints and preferences of the machines.</p>

<p>For both machine and job, the <b>rank</b> expression specifies the desirability of the match (where higher numbers mean better matches). For example, a job ClassAd may contain the following expressions:</p> 
<pre>Requirements = (Arch == &quot;INTEL&quot;) &amp;&amp; (OpSys == &quot;LINUX&quot;)
Rank         = TARGET.Memory + TARGET.Mips
</pre>
<p>In this case, the job requires a 32-bit Intel processor running a Linux operating system. Among all such computers, the customer prefers those with large physical memories and high MIPS ratings. Since the <b>Rank</b> is a user-specified metric, any expression may be used to specify the perceived desirability of the match. The <i>condor_negotiator</i> daemon runs algorithms to deliver the best resource (as defined by the <b>rank</b> expression), while satisfying other required criteria.</p>
<p>Similarly, the machine may place constraints and preferences on the jobs that it will run by setting the machine's configuration. For example,</p> 
<pre>Friend        = Owner == &quot;tannenba&quot; || Owner == &quot;wright&quot;
ResearchGroup = Owner == &quot;jbasney&quot; || Owner == &quot;raman&quot;
Trusted       = Owner != &quot;rival&quot; &amp;&amp; Owner != &quot;riffraff&quot;
START         = Trusted &amp;&amp; ( ResearchGroup || LoadAvg &lt; 0.3 &amp;&amp; KeyboardIdle &gt; 15*60 )
RANK          = Friend + ResearchGroup*10
</pre>
<p>The above policy states that the computer will never run jobs owned by users rival and riffraff, while the computer will always run a job submitted by members of the research group. Furthermore, jobs submitted by friends are preferred to other foreign jobs, and jobs submitted by the research group are preferred to jobs submitted by friends.</p>
<p><b>Note:</b> Because of the dynamic nature of ClassAd expressions, there is no a priori notion of an integer-valued expression, a real-valued expression, etc. However, it is intuitive to think of the <b>Requirements</b> and <b>Rank</b> expressions as integer-valued and real-valued expressions, respectively. If the actual type of the expression is not of the expected type, the value is assumed to be zero.</p> <h3>Querying with ClassAd Expressions</h3>
<p>The flexibility of this system may also be used when querying ClassAds through the condor_status and condor_q tools which allow users to supply ClassAd constraint expressions from the command line.</p>
<p>Needed syntax is different on Unix and Windows platforms, due to the interpretation of characters in forming command-line arguments. The expression must be a single command-line argument, and the resulting examples differ for the platforms. For Unix shells, single quote marks are used to delimit a single argument. For a Windows command window, double quote marks are used to delimit a single argument. Within the argument, Unix escapes the double quote mark by prepending a backslash to the double quote mark. Windows escapes the double quote mark by prepending another double quote mark. There may not be spaces in between.</p>
<p>Here are several examples. To find all computers which have had their keyboards idle for more than 60 minutes and have more than 4000 MB of memory, the desired ClassAd expression is</p> 
<pre>KeyboardIdle &gt; 60*60 &amp;&amp; Memory &gt; 4000
</pre>
<p>On a Unix platform, the command appears as</p> 
<pre>$ condor_status -const 'KeyboardIdle &gt; 60*60 &amp;&amp; Memory &gt; 4000'
Name               OpSys   Arch   State     Activity LoadAv Mem  ActvtyTime
100
slot1@altair.cs.wi LINUX   X86_64 Owner     Idle     0.000 8018 13+00:31:46
slot2@altair.cs.wi LINUX   X86_64 Owner     Idle     0.000 8018 13+00:31:47
...
...
slot1@athena.stat. LINUX   X86_64 Unclaimed Idle     0.000 7946  0+00:25:04
slot2@athena.stat. LINUX   X86_64 Unclaimed Idle     0.000 7946  0+00:25:05
...
...
</pre>
<p>The Windows equivalent command is</p> 
<pre>&gt; condor_status -const &quot;KeyboardIdle &gt; 60*60 &amp;&amp; Memory &gt; 4000&quot;
</pre>
<p>Here is an example for a Unix platform that utilizes a regular expression ClassAd function to list specific information. A file contains ClassAd information. condor_advertise is used to inject this information, and condor_status constrains the search with an expression that contains a ClassAd function.</p> 
<pre>$ cat ad
MyType = &quot;Generic&quot;
FauxType = &quot;DBMS&quot;
Name = &quot;random-test&quot;
Machine = &quot;f05.cs.wisc.edu&quot;
MyAddress = &quot;&lt;192.0.2.105:34000&gt;&quot;
DaemonStartTime = 1153192799
UpdateSequenceNumber = 1
$ condor_advertise UPDATE_AD_GENERIC ad
$ condor_status -any -constraint 'FauxType==&quot;DBMS&quot; &amp;&amp; regexp(&quot;random.*&quot;, Name, &quot;i&quot;)'
MyType               TargetType           Name
Generic              None                 random-test
</pre>
<p>The ClassAd expression describing a machine that advertises a Windows operating system:</p> 
<pre>OpSys == &quot;WINDOWS&quot;
</pre>
<p>Here are three equivalent ways on a Unix platform to list all machines advertising a Windows operating system. Spaces appear in these examples to show where they are permitted.</p> 
<pre>$ condor_status -constraint ' OpSys == &quot;WINDOWS&quot;  '
</pre>

<pre>$ condor_status -constraint OpSys==\&quot;WINDOWS\&quot;
</pre>

<pre>$ condor_status -constraint &quot;OpSys==\&quot;WINDOWS\&quot;&quot;
</pre>
<p>The equivalent command on a Windows platform to list all machines advertising a Windows operating system must delimit the single argument with double quote marks, and then escape the needed double quote marks that identify the string within the expression. Spaces appear in this example where they are permitted.</p> 
<pre>&gt; condor_status -constraint &quot; OpSys == &quot;&quot;WINDOWS&quot;&quot; &quot;
</pre>
<h2>EXTENDING CLASSADS WITH USER-WRITTEN FUNCTIONS</h2>
<p>The ClassAd language provides a rich set of functions. It is possible to add new functions to the ClassAd language without recompiling the HTCondor system or the ClassAd library. This requires implementing the new function in the C++ programming language, compiling the code into a shared library, and telling HTCondor where in the file system the shared library lives.</p>
<p>While the details of the ClassAd implementation are beyond the scope of this document, the ClassAd source distribution ships with an example source file that extends ClassAds by adding two new functions, named todays_date() and double(). This can be used as a model for users to implement their own functions. To deploy this example extension, follow the following steps on Linux:</p> <ul> <li>Download the ClassAd source distribution from &lt;http://www.cs.wisc.edu/condor/classad&gt;.</li> <li>Unpack the tarball.</li> <li>Inspect the source file <b>shared.cpp</b>. This one file contains the whole extension.</li> <li>Build <b>shared.cpp</b> into a shared library. On Linux, the command line to do so is</li>
</ul> 
<pre>$ g++ -DWANT_CLASSAD_NAMESPACE -I. -shared -o shared.so \
  -Wl,-soname,shared.so -o shared.so -fPIC shared.cpp
</pre>
<dl> 
<dt>•</dt> 
<dd>Copy the file <b>shared.so</b> to a location that all of the HTCondor tools and daemons can read.</dd>
</dl> 
<pre>$ cp shared.so `condor_config_val LIBEXEC`
</pre>
<dl> 
<dt>•</dt> 
<dd>Tell HTCondor to load the shared library into all tools and daemons, by setting the CLASSAD_USER_LIBS &lt;href=&quot;../admin-manual/configuration/global.html#CLASSAD_USER_LIBS&quot;&gt; configuration variable to the full name of the shared library. In this case,</dd>
</dl> 
<pre>CLASSAD_USER_LIBS = $(LIBEXEC)/shared.so
</pre>
<ul> <li>Restart HTCondor.</li> <li>Test the new functions by running</li>
</ul> 
<pre>$ condor_status -format &quot;%s\n&quot; todays_date()
</pre>

 <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
