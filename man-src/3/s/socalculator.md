---
title: "SoCalculator(3)"
name: "socalculator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socalculator/"
description: "SoCalculator – a general-purpose calculator"
---

<p>SoCalculator – a general-purpose calculator</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoCalculator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCalculator.h&gt;</code></pre><p>Inputs from class SoCalculator:</p><p>SoMFFloat a SoMFFloat b SoMFFloat c SoMFFloat d SoMFFloat e SoMFFloat f SoMFFloat g SoMFFloat h SoMFVec3f A SoMFVec3f B SoMFVec3f C SoMFVec3f D SoMFVec3f E SoMFVec3f F SoMFVec3f G SoMFVec3f H SoMFString expression</p><p>Outputs from class SoCalculator:</p><p>(SoMFFloat) oa (SoMFFloat) ob (SoMFFloat) oc (SoMFFloat) od (SoMFVec3f) oA (SoMFVec3f) oB (SoMFVec3f) oC (SoMFVec3f) oD</p><p>Methods from class SoCalculator:</p><pre><code>SoCalculator()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
virtual int getOutputs(SoEngineOutputList &amp;list) const
SoEngineOutput * getOutput(const SbName &amp;outputName) const
SbBool getOutputName(const SoEngineOutput *output, SbName &amp;outputName) const
SoEngine * copy() const
static SoEngine * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoEngineList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This engine is a general-purpose calculator. The calculator operates on floating-point values and 3D floating-point vectors. The engine takes up to eight inputs of each type (<b>SoMFFloat</b> and <b>SoMFVec3f</b>), and produces up to four outputs of each type.</p>
<p>Each input field (<b>a</b>-<b>h</b>, <b>A</b>-<b>H</b>) can have multiple values, allowing the engine to evaluate the expression with different values in parallel. Some inputs may have more values than others. In such cases, the last value of the shorter inputs will be repeated as necessary.</p>
<p>The <b>expression</b> input string specifies the expression to be evaluated. An expression can consist of multiple subexpressions. Several subexpressions can be specified in one string, separated by semicolons (;). Alternatively, the subexpressions can be stored in separate strings in the multiple-valued input field.</p>
<p>Each subexpression is of the form:</p>
<pre>&lt;lhs&gt; = &lt;rhs&gt;
</pre><p><br/>
The <b>&lt;lhs&gt;</b> can be any one of the outputs or a temporary variable. The engine provides 8 temporary floating-point variables (ta, tb, tc, td, te, tf, tg, and th), and 8 temporary vector variables (tA, tB, tC, tD, tE, tF, tG, and tH). You can assign a value to one component of a vector output (<b>A</b>-<b>H</b>) or a vector variable (<b>tA</b>-<b>tH</b>) by using the [] operator. For example, oA[0] = &lt;rhs&gt;, will evaluate the right hand side and assign the value to the first component of the output vector <b>oA</b>.</p><p>The <b>&lt;rhs&gt;</b> supports arithmetic, logical and conditional operators. They are:</p>
<pre>(unary)   !, -
(binary)  +, -, *, /, %, &lt;, &gt; &lt;=, &gt;=, ==, !=, &amp;&amp;, ||
(ternary) ? : 
</pre><p><br/>
The ternary operator is a conditional operator. For example, <b>a ? b : c</b> evaluates to b if a != 0, and to c if a==0.</p><p>Valid operands for the <b>&lt;rhs&gt;</b> include the inputs, outputs, temporary variables, and their components (e.g. oA[0]). Operands can also be numeric constants (e.g. 1.0), pre-defined named constants, or pre-defined functions.</p>
<p>The named constants are:</p>
<pre>MAXFLOAT 
MINFLOAT  
M_E 
M_LOG2E 
M_LOG10E 
M_LN2 
M_LN10 
M_PI 
M_SQRT2  = sqrt(2)
M_SQRT1_2 = sqrt(1/2)
</pre><p><br/>
Most of the pre-defined functions come from the math library:</p><pre>cos, sin, tan, 
acos, asin, atan, atan2, 
cosh, sinh, tanh,
sqrt, pow, exp, log, log10,
ceil, floor, fabs, fmod. 
</pre><p><br/>
Other functions are defined by <b>SoCalculator</b>. They are:</p><pre>rand(f) - Random number generator
cross(v1, v2) - Vector cross product 
dot(v1, v2) - Vector dot product 
length(v) - Vector length
normalize(v) - Normalize vector
vec3f(f1, f2, f3) - Generate a vector from 3 floats
</pre><p><br/>
The subexpressions are evaluated in order, so a variable set in the &lt;lhs&gt; of an earlier expression may be used in the &lt;rhs&gt; of a later expression.</p><p>Note, when the input has multiple values, all the subexpressions specified in the <b>expression</b> are applied to all the multiple input values. This is unlike the <b>SoBoolOperation</b> engine, where each operation is applied only to the corresponding entries of the input data. Note also, that even though the inputs and outputs can have multiple values the [] operator is only for indexing into the values of a single vector. It does not index into the multiple values of a field. For example, if the floating-point input field <b>a</b> has two values: 1.0, and 2.0, then the expression</p>
<pre>&quot;oA[0]=a; oA[1]=a; oA[2]=0.0&quot;
</pre><p><br/>
will produce two output vectors in <b>oA</b>: (1.0, 1.0, 0.0) and (2.0, 2.0, 0.0).</p><p>Examples of expressions:</p>
<pre>&quot;ta = oA[0]*floor(a)&quot;
&quot;tb = (a+b)*sin(M_PI)&quot;
&quot;oA = vec3f(ta, tb, ta+tb)&quot;
&quot;oB = normalize(oA)&quot;
&quot;ta = a; tb = sin(ta); oA = vec3f(ta, tb, 0)&quot;</pre> <h2>INPUTS</h2><p><b>SoMFFloat	</b><b></b><b>a</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>b</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>c</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>d</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>e</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>f</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>g</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>h</b> <br/> <br/> Inputs a-h are the floating-point values.</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>A</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>B</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>C</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>D</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>E</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>F</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>G</b> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>H</b> <br/> <br/> Inputs A-H are the vectors.</p>
<p> <br/> <br/> <b>SoMFString	</b><b></b><b>expression</b> <br/> <br/> The expression to be evaluated.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFFloat)	</b><b></b><b>oa</b><b></b> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>ob</b><b></b> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>oc</b><b></b> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>od</b><b></b> <br/> <br/> Outputs oa-od are the floating-point values.</p>
<p> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>oA</b><b></b> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>oB</b><b></b> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>oC</b><b></b> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>oD</b><b></b> <br/> <br/> Outputs oA-oD are the vectors.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCalculator</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Calculator {</b>
a	0
b	0
c	0
d	0
e	0
f	0
g	0
h	0
A	0 0 0
B	0 0 0
C	0 0 0
D	0 0 0
E	0 0 0
F	0 0 0
G	0 0 0
H	0 0 0
expression	&quot;&quot;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoBoolOperation</b></p>
