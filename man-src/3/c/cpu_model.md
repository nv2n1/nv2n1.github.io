---

title: "cpu_model(3)"
name: "cpu_model"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_model/"
description: "cpu_model – Contains the Intel CPU submodel. Allegro game programming library."
---

<p>cpu_model – Contains the Intel CPU submodel. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int cpu_model;</code></pre><h2>DESCRIPTION</h2>
<p>Contains the CPU submodel, where applicable. Allegro defines at least the following CPU family types (see include/allegro/system.h for a more complete list):</p>

<pre>   CPU_FAMILY_I586:
      CPU_MODEL_PENTIUM, CPU_MODEL_K5, CPU_MODEL_K6
   
   CPU_FAMILY_I686:
      CPU_MODEL_PENTIUMPRO, CPU_MODEL_PENTIUMII,
      CPU_MODEL_PENTIUMIIIKATMAI, CPU_MODEL_PENTIUMIIICOPPERMINE,
      CPU_MODEL_ATHLON, CPU_MODEL_DURON
   
   CPU_FAMILY_EXTENDED:
      CPU_MODEL_PENTIUMIV, CPU_MODEL_XEON,
      CPU_MODEL_ATHLON64, CPU_MODEL_OPTERON
   
   CPU_FAMILY_POWERPC:
      CPU_MODEL_POWERPC_x, for x=601-604, 620, 750, 7400, 7450
   </pre><p>You can read this variable after you have called check_cpu() (which is automatically called by allegro_init()). Make sure you check the cpu_family and cpu_vendor so you know which models make sense to check.</p> <h2>SEE ALSO</h2>
<p><b>check_cpu</b>(3alleg4), <b>cpu_vendor</b>(3alleg4), <b>cpu_family</b>(3alleg4), <b>cpu_capabilities</b>(3alleg4), <b>allegro_init</b>(3alleg4)</p>
