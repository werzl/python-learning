# Task

## Write me a function that takes the following:

### Example Input:
```
Here is a ~bold phrase~ with a break.
This is a new sentence.

Now a list:
* Item 1
  * Sub-item A
  * Sub-Item B
* Item 2
This is a new paragraph.
```

## And returns:
```
<p>Here is a <strong>bold phrase</strong> with a break.<br>This is a new
sentence.</p>
<p>Now a list:</p>
<ul>
<li>Item 1 </li>
<ul>
<li>Sub-item A</li>
<li>Sub-item B</li>
</ul>
<li>Item 2 </li>
</ul>
<p>This is a new paragraph.</p>
```