# Long Novel Summarization Plan

Suppose the novel is quite long and you can not read it within your context window. Please follow the steps below the accomplish the task.

## Step 1: Epub to Txt

Run `extract_text_from_epub.py` with a command of epub file name. This script puts the xhtml chapter contents (extensions are modified to txt) under `product/` directory and generate `product/book_info.json` contains the meta information of the book (which also contains the order of the chapters in "spine" property).

## Step 2: Determine the number of subagent needed

Use `count_tokens.py` to obtain the total tokens of txt files under a given directory. For example,

```python
python count_summary_tokens.py product
```

print the total number of tokens of the book.
Suppose each subagent can proceed around~100k context window. You can determine the required number of subagents by the following formula for the next step.

NUM_OF_SUBAGENT_NEEDED = ROUND_UP(BOOK_TOKEN / 50k) + 1

## Step 3: Summarize each txt using `text-summarizer` subagent

You should use subagents in parallel to summarize each file within `product\` and produce a summarized version of each file in `summary\` directory (already created).

For example, to summarize `product\xxx.txt`, the subagent should generate `summary\xxx_summary.txt`.

You should allocate evenly the txt files within `product\` to the subagent.

Remember to delegate the summary tasks to text-summarizer subagents **in parallel**. use the Task tool with subagent_type="text-summarizer" and provide a detailed prompt for each subagent what you want it to do. You don't need to check the directory of `product` by yourself!

## Step 4: Combine all summarized txt and output final summary

Please read all txt files under the `summary` directory (which is a summary of each chapter) according to `product/book_info.json` and use the principle of `text-summarizer` subagent to summary the whole story.

Now, Implement the above workflow with "Le_Syndrome_du_spaghetti.epub".
